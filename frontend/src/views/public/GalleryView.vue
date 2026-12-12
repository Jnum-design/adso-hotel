<script setup>
import { onMounted, ref } from 'vue';
import { fetchGallery } from '@/services/galleryService';

const backendUrl = import.meta.env.VITE_BACKEND_URL || "http://127.0.0.1:8000";

const images = ref([]);
const isLoading = ref(true);
const errorMessage = ref("");

const getImageUrl = (path) => {
    if (!path) return "";
    if (path.startsWith("http")) return path;
    return `${backendUrl}${path}`;
};

const loadGallery = async () => {
    isLoading.value = true;
    errorMessage.value = "";
    try {
        images.value = await fetchGallery();
    } catch (error) {
        errorMessage.value = error.response?.data?.detail || "No se pudo cargar la galería.";
    } finally {
        isLoading.value = false;
    }
};

onMounted(loadGallery);
</script>

<template>
    <section class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div class="mb-6">
            <h1 class="text-2xl sm:text-3xl font-bold text-slate-800">Galería</h1>
            <p class="text-sm text-slate-500 mt-1">
                Conoce los espacios y detalles de nuestro hotel.
            </p>
        </div>

        <div v-if="isLoading" class="flex flex-col items-center justify-center py-20 text-slate-500">
            <i class="fa-solid fa-circle-notch fa-spin text-3xl text-sky-600 mb-3"></i>
            <p class="text-sm font-medium">Cargando galería...</p>
        </div>

        <div v-else-if="errorMessage" class="rounded-2xl bg-white border border-slate-100 p-8 text-center shadow-sm">
            <p class="text-sm text-rose-600">{{ errorMessage }}</p>
        </div>

        <div v-else-if="images.length === 0" class="rounded-2xl bg-white border border-slate-100 p-12 text-center shadow-sm">
            <div class="mx-auto mb-3 flex h-14 w-14 items-center justify-center rounded-full bg-slate-100 text-slate-400 text-2xl">
                <i class="fa-solid fa-images"></i>
            </div>
            <p class="text-sm text-slate-500">Todavía no hay imágenes en la galería.</p>
        </div>

        <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
            <figure
                v-for="image in images"
                :key="image.id"
                class="group overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm hover:shadow-md transition-all"
            >
                <div class="aspect-[4/3] overflow-hidden bg-slate-100">
                    <img
                        :src="getImageUrl(image.url)"
                        :alt="image.title || 'Imagen del hotel'"
                        class="h-full w-full object-cover group-hover:scale-105 transition-transform duration-300"
                        loading="lazy"
                    />
                </div>
                <figcaption v-if="image.title" class="px-4 py-3 text-sm font-medium text-slate-700 capitalize">
                    {{ image.title }}
                </figcaption>
            </figure>
        </div>
    </section>
</template>
