<script setup>
import { computed, onMounted, ref } from 'vue';
import { useRoute } from 'vue-router';
import { fetchRoomById } from '@/services/roomService';

const route = useRoute();
const backendUrl = import.meta.env.VITE_BACKEND_URL || "http://127.0.0.1:8000";

const room = ref(null);
const isLoading = ref(true);
const errorMessage = ref("");
const activeImage = ref(0);

const roomStatuses = {
    disponible: { label: "Disponible", badge: "bg-emerald-100 text-emerald-700 border-emerald-200" },
    ocupada: { label: "Ocupada", badge: "bg-amber-100 text-amber-700 border-amber-200" },
    mantenimiento: { label: "Mantenimiento", badge: "bg-rose-100 text-rose-700 border-rose-200" },
};

const getStatus = (status) => {
    return roomStatuses[status] || { label: status, badge: "bg-slate-100 text-slate-700 border-slate-200" };
};

const getImageUrl = (path) => {
    if (!path) return "";
    if (path.startsWith("http")) return path;
    return `${backendUrl}${path}`;
};

const formatCurrency = (value) => {
    return new Intl.NumberFormat("es-CO", {
        style: "currency",
        currency: "COP",
        maximumFractionDigits: 0,
    }).format(Number(value || 0));
};

const images = computed(() => (Array.isArray(room.value?.images) ? room.value.images : []));
const amenities = computed(() => (Array.isArray(room.value?.amenities) ? room.value.amenities : []));
const hasDiscount = computed(() => Number(room.value?.discount_percent) > 0);

const finalPrice = computed(() => {
    const price = Number(room.value?.price_per_night || 0);
    const discount = Number(room.value?.discount_percent || 0);
    return Math.round(price * (100 - discount) / 100);
});

const loadRoom = async () => {
    isLoading.value = true;
    errorMessage.value = "";
    try {
        room.value = await fetchRoomById(route.params.room_id);
    } catch (error) {
        errorMessage.value = error.response?.data?.detail || "No se pudo cargar la habitación.";
    } finally {
        isLoading.value = false;
    }
};

onMounted(loadRoom);
</script>

<template>
    <section class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <router-link
            to="/rooms"
            class="inline-flex items-center gap-2 text-sm font-medium text-slate-500 hover:text-sky-600 transition-colors mb-6"
        >
            <i class="fa-solid fa-arrow-left"></i>
            <span>Volver a habitaciones</span>
        </router-link>

        <div v-if="isLoading" class="flex flex-col items-center justify-center py-20 text-slate-500">
            <i class="fa-solid fa-circle-notch fa-spin text-3xl text-sky-600 mb-3"></i>
            <p class="text-sm font-medium">Cargando habitación...</p>
        </div>

        <div v-else-if="errorMessage" class="rounded-2xl bg-white border border-slate-100 p-10 text-center shadow-sm">
            <div class="mx-auto mb-3 flex h-14 w-14 items-center justify-center rounded-full bg-rose-50 text-rose-500 text-2xl">
                <i class="fa-solid fa-circle-exclamation"></i>
            </div>
            <p class="text-sm text-rose-600">{{ errorMessage }}</p>
        </div>

        <div v-else-if="room" class="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <!-- Imágenes -->
            <div>
                <div class="relative aspect-[4/3] overflow-hidden rounded-2xl border border-slate-200 bg-slate-100">
                    <img
                        v-if="images.length > 0"
                        :src="getImageUrl(images[activeImage])"
                        :alt="`Habitación ${room.room_number}`"
                        class="h-full w-full object-cover"
                    />
                    <div v-else class="h-full w-full flex flex-col items-center justify-center text-slate-400 gap-2">
                        <i class="fa-solid fa-bed text-4xl"></i>
                        <span class="text-sm">Sin imágenes disponibles</span>
                    </div>

                    <span
                        v-if="hasDiscount"
                        class="absolute top-4 left-4 rounded-full bg-rose-600 px-3 py-1 text-xs font-bold text-white shadow"
                    >
                        -{{ room.discount_percent }}%
                    </span>
                </div>

                <div v-if="images.length > 1" class="mt-3 grid grid-cols-4 sm:grid-cols-5 gap-3">
                    <button
                        v-for="(img, idx) in images"
                        :key="idx"
                        type="button"
                        @click="activeImage = idx"
                        class="aspect-square overflow-hidden rounded-lg border bg-slate-100 transition-all"
                        :class="activeImage === idx ? 'border-sky-500 ring-2 ring-sky-200' : 'border-slate-200 opacity-80 hover:opacity-100'"
                    >
                        <img :src="getImageUrl(img)" alt="Miniatura" class="h-full w-full object-cover" />
                    </button>
                </div>
            </div>

            <!-- Información -->
            <div class="flex flex-col">
                <div class="flex flex-wrap items-center gap-3">
                    <h1 class="text-2xl sm:text-3xl font-bold text-slate-800 capitalize">{{ room.type }}</h1>
                    <span
                        class="inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold capitalize"
                        :class="getStatus(room.status).badge"
                    >
                        {{ getStatus(room.status).label }}
                    </span>
                </div>

                <p class="mt-1 text-slate-500">
                    Habitación <span class="font-semibold text-slate-700"># {{ room.room_number }}</span>
                </p>

                <p class="mt-4 text-sm leading-relaxed text-slate-600">
                    {{ room.description || "Una habitación cómoda y acogedora para descansar." }}
                </p>

                <div class="mt-5 flex flex-wrap gap-4 text-sm text-slate-600">
                    <span class="inline-flex items-center gap-2">
                        <i class="fa-solid fa-user-group text-sky-600"></i>
                        Capacidad: {{ room.capacity }} {{ room.capacity === 1 ? "persona" : "personas" }}
                    </span>
                    <span class="inline-flex items-center gap-2">
                        <i class="fa-solid fa-hashtag text-sky-600"></i>
                        N.º {{ room.room_number }}
                    </span>
                </div>

                <!-- Amenidades -->
                <div class="mt-6">
                    <h2 class="text-sm font-bold uppercase tracking-wide text-slate-700">Amenidades</h2>
                    <div v-if="amenities.length > 0" class="mt-3 flex flex-wrap gap-2">
                        <span
                            v-for="(item, idx) in amenities"
                            :key="idx"
                            class="inline-flex items-center gap-1.5 rounded-full bg-sky-50 border border-sky-200 px-3 py-1 text-xs font-medium text-sky-700"
                        >
                            <i class="fa-solid fa-check text-[10px]"></i>
                            {{ item }}
                        </span>
                    </div>
                    <p v-else class="mt-2 text-sm text-slate-400">Sin amenidades registradas.</p>
                </div>

                <!-- Precio -->
                <div class="mt-8 rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
                    <p class="text-xs font-bold uppercase tracking-wide text-slate-500">Precio por noche</p>

                    <div v-if="hasDiscount" class="mt-2">
                        <p class="text-sm text-slate-400 line-through">
                            {{ formatCurrency(room.price_per_night) }}
                        </p>
                        <div class="flex items-center gap-3">
                            <p class="text-3xl font-bold text-sky-700">{{ formatCurrency(finalPrice) }}</p>
                            <span class="rounded-full bg-rose-100 px-2.5 py-0.5 text-xs font-semibold text-rose-700">
                                -{{ room.discount_percent }}%
                            </span>
                        </div>
                    </div>

                    <p v-else class="mt-2 text-3xl font-bold text-slate-800">
                        {{ formatCurrency(room.price_per_night) }}
                    </p>
                </div>
            </div>
        </div>
    </section>
</template>
