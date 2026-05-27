from sqlmodel import Session, select
from app.models.enterprise import Enterprise
from app.models.relation import SupplyChainRelation


ROLE_INDEX = {
    "core_company": 0,
    "supplier": 1,
    "dealer": 2,
    "logistics": 3,
    "payer": 4,
    "payee": 5,
}


def get_graph(session: Session, abnormal_only: bool = False) -> dict:
    enterprises = session.exec(select(Enterprise)).all()
    relations_query = select(SupplyChainRelation)
    if abnormal_only:
        relations_query = relations_query.where(SupplyChainRelation.is_abnormal == True)  # noqa: E712
    relations = session.exec(relations_query).all()
    amount_by_node: dict[int, float] = {}
    for relation in relations:
        amount_by_node[relation.source_enterprise_id] = amount_by_node.get(relation.source_enterprise_id, 0) + relation.amount
        amount_by_node[relation.target_enterprise_id] = amount_by_node.get(relation.target_enterprise_id, 0) + relation.amount
    used_ids = {r.source_enterprise_id for r in relations} | {r.target_enterprise_id for r in relations}
    nodes = [
        {
            "id": str(e.id),
            "name": e.name,
            "role": e.enterprise_type,
            "risk_level": e.risk_level,
            "amount": amount_by_node.get(e.id or 0, 0),
            "category": ROLE_INDEX.get(e.enterprise_type, 1),
            "symbolSize": min(78, 28 + amount_by_node.get(e.id or 0, 0) / 900000),
        }
        for e in enterprises
        if not abnormal_only or e.id in used_ids
    ]
    links = [
        {
            "source": str(r.source_enterprise_id),
            "target": str(r.target_enterprise_id),
            "relation_type": r.relation_type,
            "amount": r.amount,
            "is_abnormal": r.is_abnormal,
            "abnormal_reason": r.abnormal_reason,
        }
        for r in relations
    ]
    categories = [{"name": name} for name in ROLE_INDEX.keys()]
    return {"nodes": nodes, "links": links, "categories": categories}
