from datetime import date, timedelta
from collections import defaultdict, deque
from typing import Optional
from sqlmodel import select
from app.models.relation import SupplyChainRelation


def _distance_to_core(relations, applicant_id: int, core_id: int) -> Optional[int]:
    graph = defaultdict(set)
    for relation in relations:
        graph[relation.source_enterprise_id].add(relation.target_enterprise_id)
        graph[relation.target_enterprise_id].add(relation.source_enterprise_id)
    queue = deque([(applicant_id, 0)])
    visited = {applicant_id}
    while queue:
        node, distance = queue.popleft()
        if node == core_id:
            return distance
        for next_node in graph[node]:
            if next_node not in visited:
                visited.add(next_node)
                queue.append((next_node, distance + 1))
    return None


def check_graph_rules(session, application):
    relations = session.exec(select(SupplyChainRelation)).all()
    edges = {(r.source_enterprise_id, r.target_enterprise_id) for r in relations}
    applicant_edges = [r for r in relations if application.applicant_enterprise_id in {r.source_enterprise_id, r.target_enterprise_id}]
    recent_cutoff = date.today() - timedelta(days=30)
    recent_partners = {
        r.target_enterprise_id if r.source_enterprise_id == application.applicant_enterprise_id else r.source_enterprise_id
        for r in applicant_edges
        if r.start_date >= recent_cutoff
    }
    has_cycle = any((b, c) in edges and (c, a) in edges for a, b in edges for c in [application.core_enterprise_id])
    pair_density = defaultdict(lambda: {"count": 0, "types": set()})
    for relation in relations:
        pair = tuple(sorted((relation.source_enterprise_id, relation.target_enterprise_id)))
        pair_density[pair]["count"] += relation.contract_count + relation.invoice_count + relation.frequency
        pair_density[pair]["types"].add(relation.relation_type)
    dense_pairs = [
        pair for pair, item in pair_density.items()
        if application.applicant_enterprise_id in pair and item["count"] >= 45 and len(item["types"]) >= 3
    ]
    chain_distance = _distance_to_core(relations, application.applicant_enterprise_id, application.core_enterprise_id)
    edge_node_warning = chain_distance is None or chain_distance > 2 or any(r.is_abnormal for r in applicant_edges)
    return [
        {
            "rule_code": "R-GRAPH-001",
            "rule_name": "短期新增交易方异常",
            "rule_category": "graph",
            "result": "warning" if len(recent_partners) >= 4 else "pass",
            "severity": "medium" if len(recent_partners) >= 4 else "low",
            "description": f"近 30 天新增交易方 {len(recent_partners)} 家。" if len(recent_partners) >= 4 else "近 30 天新增交易方数量正常。",
            "suggestion": "核实新增交易方背景和真实交易流水。" if len(recent_partners) >= 4 else "无需处理。",
        },
        {
            "rule_code": "R-GRAPH-002",
            "rule_name": "循环交易异常",
            "rule_category": "graph",
            "result": "fail" if has_cycle else "pass",
            "severity": "high" if has_cycle else "low",
            "description": "发现申请链条存在闭环交易关系。" if has_cycle else "未发现明显闭环交易。",
            "suggestion": "穿透核验上下游交易真实性。",
        },
        {
            "rule_code": "R-GRAPH-003",
            "rule_name": "关联交易过密",
            "rule_category": "graph",
            "result": "warning" if dense_pairs else "pass",
            "severity": "medium" if dense_pairs else "low",
            "description": "申请企业与同一交易方合同、发票、付款关系过密。" if dense_pairs else "未发现关联交易过密。",
            "suggestion": "关注是否存在关联交易或交易背景重复使用。" if dense_pairs else "无需处理。",
        },
        {
            "rule_code": "R-GRAPH-004",
            "rule_name": "边缘节点融资异常",
            "rule_category": "graph",
            "result": "warning" if edge_node_warning else "pass",
            "severity": "medium" if edge_node_warning else "low",
            "description": "申请企业关联异常关系、未连通核心企业或距离核心企业超过 2 层。" if edge_node_warning else "申请企业位于可解释链条内。",
            "suggestion": "重点关注交易背景和核心企业确认文件。",
        },
    ]
