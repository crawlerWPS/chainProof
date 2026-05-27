from pydantic import BaseModel


class GraphNode(BaseModel):
    id: str
    name: str
    role: str
    risk_level: str
    amount: float = 0
    category: int = 0
    symbolSize: float = 34


class GraphEdge(BaseModel):
    source: str
    target: str
    relation_type: str
    amount: float
    is_abnormal: bool
    abnormal_reason: str = ""


class GraphResponse(BaseModel):
    nodes: list[GraphNode]
    links: list[GraphEdge]
    categories: list[dict]
