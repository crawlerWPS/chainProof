export type GraphNode = {
  id: string;
  name: string;
  role: string;
  risk_level: string;
  amount: number;
  category: number;
  symbolSize: number;
};

export type GraphEdge = {
  source: string;
  target: string;
  relation_type: string;
  amount: number;
  is_abnormal: boolean;
  abnormal_reason: string;
};

export type GraphResponse = {
  nodes: GraphNode[];
  links: GraphEdge[];
  categories: { name: string }[];
};
