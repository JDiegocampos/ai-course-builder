import api from "./axios";

export const createDraft = (instruction) =>
    api.post("/courses/draft/", {
        instruction,
    });

export const getCourse = (id) =>
    api.get(`/courses/${id}/`);

export const updateCourse = (id, data) =>
    api.put(`/courses/${id}/`, data);

export const generateContent = (id) =>
    api.post(`/courses/${id}/generate-content/`);

export const getStatus = (id) =>
    api.get(`/courses/${id}/status/`);

export const publishCourse = (id) =>
    api.post(`/courses/${id}/publish/`);

export const createModule = (courseId, data) =>
    api.post(`/courses/${courseId}/modules/`, data);

export const updateModule = (id, data) =>
    api.put(`/modules/${id}/`, data);

export const deleteModule = (id) =>
    api.delete(`/modules/${id}/`);

export const sendChat = (courseId, question) =>
    api.post("/chat/", {
        course_id: courseId,
        question,
    });