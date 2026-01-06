"""
エージェントエンジン: LLM処理、自然言語理解による研究者マッチング、プロンプト定義
"""

from typing import List, Dict, Any
from langchain_google_genai import ChatGoogleGenerativeAI
try:
    from langchain_core.prompts import ChatPromptTemplate
except ImportError:
    from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from mock_data import Researcher, get_all_researchers


# ==================== Pydantic Models ====================

class TechnicalChallenge(BaseModel):
    """技術課題の構造化データ"""
    challenge: str = Field(description="アカデミアの知見が必要な最も重要な技術課題（1つ）")
    keywords: List[str] = Field(description="検索用キーワードのリスト")
    reasoning: str = Field(description="この技術課題を選定した理由と思考過程（案件情報からどのように分析し、なぜこの課題が最も重要でアカデミアの知見が必要かを詳しく説明）")


class MatchingProposal(BaseModel):
    """マッチング提案の構造化データ"""
    researcher_name: str = Field(description="研究者名")
    matching_score: float = Field(description="マッチングスコア（0-1）")
    matching_reasons: List[str] = Field(description="マッチング理由のリスト")
    relevant_expertise: List[str] = Field(description="関連する専門分野")


class ResearcherMatch(BaseModel):
    """研究者マッチング結果の構造化データ"""
    researcher_name: str = Field(description="研究者名")
    matching_score: float = Field(description="マッチングスコア（0-1）")
    matching_reason: str = Field(description="マッチング理由の簡潔な説明")


class ResearcherMatchList(BaseModel):
    """複数の研究者マッチング結果の構造化データ"""
    matches: List[ResearcherMatch] = Field(description="研究者マッチング結果のリスト")
    search_process: str = Field(description="研究者を検索・評価した過程の説明（どのように各研究者を評価し、なぜその研究者が選ばれたか）")


# ==================== Challenge Extractor ====================

class ChallengeExtractor:
    """案件情報から技術課題とキーワードを抽出するエージェント"""
    
    def __init__(self, model_name: str = "gemini-2.5-flash", temperature: float = 0.3):
        self.llm = ChatGoogleGenerativeAI(model=model_name, temperature=temperature)
        self.parser = PydanticOutputParser(pydantic_object=TechnicalChallenge)
        
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """あなたは技術開発案件の分析エキスパートです。
ユーザーが提供した開発案件情報を分析し、アカデミアの知見が必要な最も重要な技術課題を1つ選定し、研究者検索に使用するキーワードを抽出してください。

{format_instructions}

以下の点に注意してください：
1. 技術課題は1つだけ選定してください。案件情報から最も重要で、アカデミアの知見が特に必要な課題を選んでください
2. 技術課題は、学術的な研究や専門知識が必要な具体的な問題として記述してください
3. キーワードは、研究者の専門分野や研究内容とマッチングしやすい用語を抽出してください
4. 技術的な専門用語は正確に保持してください
5. reasoningフィールドには、以下の内容を詳しく記述してください：
   - 案件情報からどのように分析したか
   - 複数の技術課題候補があった場合、なぜその課題を選んだか
   - その課題がなぜ最も重要でアカデミアの知見が必要なのか
   - 選定の根拠と思考プロセス"""),
            ("human", """開発案件情報を分析してください。

【開発案件名】
{project_name}

【案件内容】
{project_content}

【業種】
{industry}""")
        ])
    
    def extract(self, project_name: str, project_content: str, industry: str) -> TechnicalChallenge:
        """案件情報から課題とキーワードを抽出"""
        prompt = self.prompt_template.format_messages(
            project_name=project_name,
            project_content=project_content,
            industry=industry,
            format_instructions=self.parser.get_format_instructions()
        )
        
        response = self.llm.invoke(prompt)
        result = self.parser.parse(response.content)
        return result


# ==================== LLM-based Search ====================

class ResearcherLLMSearch:
    """研究者データベースからLLMによる自然言語理解でマッチングする"""
    
    def __init__(self, model_name: str = "gemini-2.5-flash", temperature: float = 0.3):
        self.llm = ChatGoogleGenerativeAI(model=model_name, temperature=temperature)
        self.researchers = get_all_researchers()
        self.parser = PydanticOutputParser(pydantic_object=ResearcherMatchList)
        
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """あなたは研究パートナー探索の専門家です。
開発案件の技術課題と研究者の専門性を比較分析し、最も適切な研究者を評価・ランキングしてください。

{format_instructions}

以下の点に注意してください：
1. マッチングスコアは0.0から1.0の範囲で評価してください（1.0が最も適切）
2. 技術課題と研究者の専門分野、研究実績、キーワードの関連性を総合的に評価してください
3. マッチング理由は簡潔に、なぜその研究者が適しているかを説明してください
4. すべての研究者を評価し、スコア順にランキングしてください
5. search_processフィールドには、研究者を検索・評価した過程を詳しく記述してください（各研究者の評価ポイント、比較検討の内容、なぜその研究者が選ばれたかの根拠）
6. レスポンスは必ずJSON形式で返してください（matches配列に各研究者の評価結果を含める）"""),
            ("human", """以下の開発案件情報と研究者リストを基に、各研究者のマッチングスコアを評価してください。

【開発案件名】
{project_name}

【案件内容】
{project_content}

【業種】
{industry}

【抽出された技術課題】
{challenges}

【抽出されたキーワード】
{keywords}

【研究者リスト】
{researchers_list}

上記の研究者リストから、開発案件に最も適した研究者を評価・ランキングしてください。
各研究者について、マッチングスコア（0.0-1.0）とマッチング理由を提供してください。""")
        ])
    
    def _format_researchers_list(self) -> str:
        """研究者リストをテキスト形式に整形"""
        formatted_list = []
        for idx, researcher in enumerate(self.researchers, 1):
            researcher_text = f"""
【研究者 #{idx}】
研究者名: {researcher.name}
所属: {researcher.affiliation}
専門分野: {researcher.expertise}
キーワード: {', '.join(researcher.keywords)}
論文タイトル:
{chr(10).join([f"  - {paper}" for paper in researcher.paper_titles])}
説明: {researcher.description}
"""
            formatted_list.append(researcher_text)
        return "\n".join(formatted_list)
    
    def search(
        self,
        project_name: str,
        project_content: str,
        industry: str,
        challenges: List[str],
        keywords: List[str],
        top_k: int = 3
    ) -> List[Dict[str, Any]]:
        """開発案件情報に基づいて研究者を検索・ランキング"""
        researchers_list = self._format_researchers_list()
        
        prompt = self.prompt_template.format_messages(
            project_name=project_name,
            project_content=project_content,
            industry=industry,
            challenges="\n".join([f"- {c}" for c in challenges]),
            keywords=", ".join(keywords),
            researchers_list=researchers_list,
            format_instructions=self.parser.get_format_instructions()
        )
        
        # LLMに全研究者の評価を依頼
        response = self.llm.invoke(prompt)
        
        # レスポンスをパース
        search_process = ""
        try:
            result = self.parser.parse(response.content)
            matches_list = result.matches
            search_process = result.search_process if hasattr(result, 'search_process') else ""
        except Exception as e:
            # パースに失敗した場合、JSON形式で直接パースを試みる
            import json
            try:
                content = response.content.strip()
                # JSONコードブロックを除去
                if content.startswith('```'):
                    lines = content.split('\n')
                    content = '\n'.join(lines[1:-1]) if len(lines) > 2 else content
                elif '```json' in content:
                    start = content.find('```json') + 7
                    end = content.find('```', start)
                    content = content[start:end].strip()
                
                data = json.loads(content)
                if isinstance(data, dict) and 'matches' in data:
                    matches_list = [ResearcherMatch(**m) for m in data['matches']]
                    search_process = data.get('search_process', '')
                elif isinstance(data, list):
                    matches_list = [ResearcherMatch(**m) for m in data]
                else:
                    raise ValueError("予期しないJSON形式です")
            except (json.JSONDecodeError, ValueError) as json_error:
                raise Exception(
                    f"LLMのレスポンスをパースできませんでした: {str(e)}\n"
                    f"JSONパースエラー: {str(json_error)}\n"
                    f"レスポンス内容: {response.content[:500]}"
                ) from e
        
        # 研究者名でマッピング
        researcher_dict = {r.name: r for r in self.researchers}
        matches = []
        
        for match in matches_list:
            if match.researcher_name in researcher_dict:
                matches.append({
                    "researcher": researcher_dict[match.researcher_name],
                    "score": float(match.matching_score),
                    "rank": 0,  # 後でソートして設定
                    "matching_reason": match.matching_reason,
                    "search_process": search_process
                })
        
        # スコア順にソート
        matches.sort(key=lambda x: x["score"], reverse=True)
        
        # ランクを設定
        for idx, match in enumerate(matches[:top_k], 1):
            match["rank"] = idx
        
        return matches[:top_k]


# ==================== Proposal Agent ====================

class ProposalAgent:
    """マッチング理由を生成するエージェント"""
    
    def __init__(self, model_name: str = "gemini-2.5-flash", temperature: float = 0.5):
        self.llm = ChatGoogleGenerativeAI(model=model_name, temperature=temperature)
        self.parser = PydanticOutputParser(pydantic_object=MatchingProposal)
        
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """あなたは研究パートナー探索のソリューションアーキテクトです。
開発案件の技術課題と研究者の専門性を論理的に結びつけて、なぜその研究者が適しているのかを説明してください。

{format_instructions}

以下の点に注意してください：
1. マッチング理由は、案件の課題と研究者の専門性を具体的に結びつけて説明してください
2. 研究者の過去の研究実績や専門分野が、どのように課題解決に貢献できるかを示してください
3. 技術的な専門性のマッチングを重視してください"""),
            ("human", """以下の開発案件と研究者の情報を基に、マッチング提案を生成してください。

【開発案件名】
{project_name}

【案件内容】
{project_content}

【抽出された技術課題】
{challenges}

【抽出されたキーワード】
{keywords}

【マッチング対象の研究者】
研究者名: {researcher_name}
所属: {researcher_affiliation}
専門分野: {researcher_expertise}
キーワード: {researcher_keywords}
論文タイトル: {researcher_papers}
説明: {researcher_description}

【ベクトル類似度スコア】
{similarity_score}""")
        ])
    
    def generate_proposal(
        self,
        project_name: str,
        project_content: str,
        challenges: List[str],
        keywords: List[str],
        researcher: Researcher,
        similarity_score: float
    ) -> MatchingProposal:
        """マッチング提案を生成"""
        prompt = self.prompt_template.format_messages(
            project_name=project_name,
            project_content=project_content,
            challenges="\n".join([f"- {c}" for c in challenges]),
            keywords=", ".join(keywords),
            researcher_name=researcher.name,
            researcher_affiliation=researcher.affiliation,
            researcher_expertise=researcher.expertise,
            researcher_keywords=", ".join(researcher.keywords),
            researcher_papers="\n".join([f"- {p}" for p in researcher.paper_titles]),
            researcher_description=researcher.description,
            similarity_score=f"{similarity_score:.3f}",
            format_instructions=self.parser.get_format_instructions()
        )
        
        response = self.llm.invoke(prompt)
        result = self.parser.parse(response.content)
        return result

