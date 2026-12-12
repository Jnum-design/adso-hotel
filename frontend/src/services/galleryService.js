import apiClient from "../api/apiClient"

// Listar las imágenes públicas de la galería
export const fetchGallery = async () => {
    const response = await apiClient.get("/gallery/");
    return response.data;
};
