"""
研究者のモックデータベース
実際の実装では、Supabase等のデータベースから取得する想定
"""

from typing import List, Dict
from dataclasses import dataclass


@dataclass
class Researcher:
    """研究者情報のデータクラス"""
    name: str
    affiliation: str
    expertise: str
    keywords: List[str]
    paper_titles: List[str]
    description: str = ""


# モック研究者データ
# デウテリウム、フラーレン、分離工学に関連する研究者と、無関係な研究者を混在
MOCK_RESEARCHERS: List[Researcher] = [
    Researcher(
        name="山田 太郎",
        affiliation="東京大学 工学部 化学工学科",
        expertise="分離工学、同位体分離、カラムクロマトグラフィー",
        keywords=["同位体分離", "デウテリウム", "分離工学", "カラムクロマトグラフィー", "H/D同位体", "精密分離"],
        paper_titles=[
            "デウテリウム同位体の高効率分離技術の開発",
            "CH-π相互作用を利用した有機化合物の分離プロセス",
            "フラーレン固定相による同位体異性体の分取"
        ],
        description="同位体分離技術の専門家。特にデウテリウム創薬におけるH/D同位体異性体の分離に長年の経験を持つ。"
    ),
    Researcher(
        name="佐藤 花子",
        affiliation="京都大学 理学部 化学科",
        expertise="フラーレン化学、π-π相互作用、超分子化学",
        keywords=["フラーレン", "C60", "C70", "π-π相互作用", "CH-π相互作用", "超分子化学", "フラーレン固定相"],
        paper_titles=[
            "C60/C70フラーレン固定相の設計と応用",
            "π-π相互作用を利用した選択的分離技術",
            "フラーレン誘導体の創薬応用"
        ],
        description="フラーレン化学の第一人者。C60/C70フラーレン固定相の開発と、それを用いた選択的分離技術の研究を行っている。"
    ),
    Researcher(
        name="鈴木 一郎",
        affiliation="大阪大学 工学研究科 応用化学専攻",
        expertise="創薬化学、同位体標識化合物、代謝安定性",
        keywords=["デウテリウム創薬", "同位体標識", "代謝安定性", "医薬品開発", "H/D同位体異性体", "創薬化学"],
        paper_titles=[
            "デウテリウム創薬における代謝安定性の向上",
            "同位体標識化合物の合成と評価",
            "H/D同位体異性体の分離と創薬応用"
        ],
        description="デウテリウム創薬の専門家。同位体標識化合物の合成から分離、評価まで一貫した研究を行っている。"
    ),
    Researcher(
        name="田中 美咲",
        affiliation="東北大学 工学部 化学・バイオ工学科",
        expertise="分離プロセス工学、カラム設計、プロセス最適化",
        keywords=["分離プロセス", "カラム設計", "プロセス最適化", "精密分離", "分離工学", "プロセス開発"],
        paper_titles=[
            "高精度分離カラムの設計指針",
            "同位体分離プロセスの最適化",
            "工業スケールでの精密分離技術"
        ],
        description="分離プロセス工学の専門家。カラム設計からプロセス最適化まで、実用的な分離技術の開発に従事。"
    ),
    Researcher(
        name="高橋 健太",
        affiliation="名古屋大学 工学研究科 材料化学専攻",
        expertise="固定相材料、吸着剤設計、材料化学",
        keywords=["固定相", "吸着剤", "材料設計", "分離材料", "固定相開発", "材料化学"],
        paper_titles=[
            "高性能分離固定相の分子設計",
            "新規吸着剤の開発と評価",
            "分離材料の構造と性能の相関"
        ],
        description="分離用固定相材料の開発を専門とする。新規材料の設計から性能評価まで幅広く研究。"
    ),
    Researcher(
        name="伊藤 さくら",
        affiliation="九州大学 農学部 生物資源環境学科",
        expertise="農業工学、土壌改良、作物栽培",
        keywords=["農業工学", "土壌改良", "作物栽培", "農業技術", "持続可能な農業"],
        paper_titles=[
            "有機農業における土壌改良技術",
            "持続可能な作物栽培システム",
            "農業機械の効率化に関する研究"
        ],
        description="農業工学の専門家。持続可能な農業技術の開発に従事。"
    ),
    Researcher(
        name="渡辺 雄一",
        affiliation="北海道大学 工学部 情報エレクトロニクス学科",
        expertise="機械学習、深層学習、AI応用",
        keywords=["機械学習", "深層学習", "AI", "データサイエンス", "ニューラルネットワーク"],
        paper_titles=[
            "深層学習による画像認識の高精度化",
            "機械学習を用いた予測モデルの構築",
            "AI技術の産業応用"
        ],
        description="機械学習・AIの専門家。深層学習技術の開発と産業応用に従事。"
    ),
    Researcher(
        name="中村 麻衣",
        affiliation="筑波大学 生命環境科学研究科 環境科学専攻",
        expertise="環境化学、大気汚染、環境分析",
        keywords=["環境化学", "大気汚染", "環境分析", "環境モニタリング", "環境評価"],
        paper_titles=[
            "大気中の微粒子の分析技術",
            "環境汚染物質の検出と評価",
            "環境モニタリングシステムの開発"
        ],
        description="環境化学の専門家。大気汚染物質の分析と環境評価に従事。"
    ),
    Researcher(
        name="小林 翔太",
        affiliation="早稲田大学 理工学部 応用化学科",
        expertise="有機合成化学、触媒化学、反応開発",
        keywords=["有機合成", "触媒", "反応開発", "有機化学", "合成化学", "触媒反応"],
        paper_titles=[
            "新規触媒による有機合成反応の開発",
            "不斉合成反応の高効率化",
            "グリーンケミストリーの実現"
        ],
        description="有機合成化学の専門家。新規触媒の開発と有機合成反応の効率化に従事。"
    ),
    Researcher(
        name="加藤 優子",
        affiliation="慶應義塾大学 理工学部 化学科",
        expertise="分析化学、質量分析、分析機器開発",
        keywords=["分析化学", "質量分析", "分析機器", "分析技術", "分光分析", "分析手法"],
        paper_titles=[
            "高感度質量分析装置の開発",
            "同位体分析の新手法",
            "分析機器の自動化技術"
        ],
        description="分析化学の専門家。質量分析装置の開発と分析手法の改良に従事。"
    )
]


def get_all_researchers() -> List[Researcher]:
    """全研究者データを取得"""
    return MOCK_RESEARCHERS


def get_researcher_by_name(name: str) -> Researcher:
    """名前で研究者を検索"""
    for researcher in MOCK_RESEARCHERS:
        if researcher.name == name:
            return researcher
    raise ValueError(f"研究者 '{name}' が見つかりません")

