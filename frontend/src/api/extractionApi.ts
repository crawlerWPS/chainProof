import { api } from "./client";
import type { ExtractionResult } from "../types/extraction";

export const extractionApi = {
  auto: async (documentId: number) => (await api.post<ExtractionResult>(`/documents/${documentId}/auto-extract`)).data,
  classify: async (documentId: number) => (await api.post(`/documents/${documentId}/classify-by-kimi`)).data,
  extract: async (documentId: number) => (await api.post<ExtractionResult>(`/documents/${documentId}/extract-by-kimi`)).data,
  get: async (documentId: number) => (await api.get<ExtractionResult>(`/documents/${documentId}/extracted-fields`)).data
};
