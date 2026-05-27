import { api } from "./client";
import type { DocumentRecord } from "../types/document";

export const documentApi = {
  byApplication: async (applicationId: number) => (await api.get<DocumentRecord[]>(`/documents/application/${applicationId}`)).data,
  upload: async (applicationId: number, files: File[], documentType: string) => {
    const form = new FormData();
    form.append("application_id", String(applicationId));
    form.append("document_type", documentType);
    files.forEach((file) => form.append("files", file));
    return (await api.post<DocumentRecord[]>("/documents/upload", form)).data;
  }
};
