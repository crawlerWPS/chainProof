import { api } from "./client";
import type { GraphResponse } from "../types/graph";

export const graphApi = {
  get: async () => (await api.get<GraphResponse>("/graph")).data,
  abnormal: async () => (await api.get<GraphResponse>("/graph/abnormal")).data
};
