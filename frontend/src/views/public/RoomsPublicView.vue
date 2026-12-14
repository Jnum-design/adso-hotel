<script setup>
import { computed, onMounted, ref } from 'vue';
import { fetchRooms } from '@/services/roomService';

const backendUrl = import.meta.env.VITE_BACKEND_URL || "http://127.0.0.1:8000";

const rooms = ref([]);
const isLoading = ref(false);
const errorMessage = ref("");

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

const hasDiscount = (room) => Number(room.discount_percent) > 0;

const finalPrice = (room) => {
    const price = Number(room.price_per_night || 0);
    const discount = Number(room.discount_percent || 0);
    return Math.round(price * (100 - discount) / 100);
};

const PAGE_SIZE = 6;
const visibleCount = ref(PAGE_SIZE);

const totalRooms = computed(() => rooms.value.length);

const visibleRooms = computed(() => rooms.value.slice(0, visibleCount.value));

const hasMoreRooms = computed(() => visibleCount.value < totalRooms.value);

const loadMore = () => {
    visibleCount.value = Math.min(totalRooms.value, visibleCount.value + PAGE_SIZE);
};

const loadRooms = async () => {
    isLoading.value = true;
    errorMessage.value = "";
    try {
        rooms.value = await fetchRooms();
        visibleCount.value = PAGE_SIZE;
    } catch (error) {
        errorMessage.value = error.response?.data?.detail || "No se pudieron cargar las habitaciones.";
    } finally {
        isLoading.value = false;
    }
};

onMounted(loadRooms);
</script>

<template>
    <section class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div class="mb-6">
            <h1 class="text-2xl sm:text-3xl font-bold text-slate-800">Nuestras habitaciones</h1>
            <p class="text-sm text-slate-500 mt-1">
                Elige el espacio ideal para tu estadía en Puerto Asís.
            </p>
        </div>

        <div v-if="isLoading" class="flex flex-col items-center justify-center py-20 text-slate-500">
            <i class="fa-solid fa-circle-notch fa-spin text-3xl text-sky-600 mb-3"></i>
            <p class="text-sm font-medium">Cargando habitaciones...</p>
        </div>

        <div v-else-if="errorMessage" class="rounded-2xl bg-white border border-slate-100 p-8 text-center shadow-sm">
            <p class="text-sm text-rose-600">{{ errorMessage }}</p>
        </div>

        <div v-else-if="rooms.length === 0" class="rounded-2xl bg-white border border-slate-100 p-12 text-center shadow-sm">
            <div class="mx-auto mb-3 flex h-14 w-14 items-center justify-center rounded-full bg-slate-100 text-slate-400 text-2xl">
                <i class="fa-solid fa-door-open"></i>
            </div>
            <p class="text-sm text-slate-500">Todavía no hay habitaciones registradas.</p>
        </div>

        <template v-else>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
            <router-link
                v-for="room in visibleRooms"
                :key="room.id"
                :to="`/rooms/${room.id}`"
                class="group flex flex-col overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm hover:shadow-md hover:border-sky-300 transition-all"
            >
                <div class="relative aspect-[5/3] bg-slate-100">
                    <img
                        v-if="room.images && room.images.length > 0"
                        :src="getImageUrl(room.images[0])"
                        :alt="`Habitación ${room.room_number}`"
                        class="h-full w-full object-cover group-hover:scale-105 transition-transform duration-300"
                    />
                    <div v-else class="h-full w-full flex items-center justify-center text-slate-400 text-3xl">
                        <i class="fa-solid fa-bed"></i>
                    </div>

                    <span
                        v-if="hasDiscount(room)"
                        class="absolute top-2.5 left-2.5 rounded-full bg-rose-600 px-2.5 py-0.5 text-[11px] font-bold text-white shadow"
                    >
                        -{{ room.discount_percent }}%
                    </span>

                    <span
                        class="absolute bottom-2.5 left-2.5 inline-flex items-center rounded-full border px-2.5 py-0.5 text-[11px] font-semibold capitalize backdrop-blur"
                        :class="getStatus(room.status).badge"
                    >
                        {{ getStatus(room.status).label }}
                    </span>
                </div>

                <div class="flex flex-col flex-grow p-4">
                    <h2 class="text-base font-bold text-slate-800 capitalize">
                        {{ room.type }}
                        <span class="text-slate-400 font-semibold"># {{ room.room_number }}</span>
                    </h2>

                    <p class="mt-1.5 text-xs text-slate-500 line-clamp-2">
                        {{ room.description || "Una habitación cómoda y acogedora para descansar." }}
                    </p>

                    <p class="mt-1.5 text-[11px] text-slate-400">
                        <i class="fa-solid fa-user-group mr-1"></i>
                        Hasta {{ room.capacity }} {{ room.capacity === 1 ? "persona" : "personas" }}
                    </p>

                    <div v-if="room.amenities && room.amenities.length > 0" class="mt-2 flex flex-wrap gap-1.5">
                        <span
                            v-for="(amenity, idx) in room.amenities.slice(0, 3)"
                            :key="idx"
                            class="rounded-full bg-sky-50 border border-sky-100 px-2 py-0.5 text-[10px] font-medium text-sky-700"
                        >
                            {{ amenity }}
                        </span>
                    </div>

                    <div class="mt-auto flex items-end justify-between border-t border-slate-100 pt-3">
                        <div>
                            <p v-if="hasDiscount(room)" class="text-[11px] text-slate-400 line-through">
                                {{ formatCurrency(room.price_per_night) }}
                            </p>
                            <p class="text-lg font-bold text-sky-700 leading-tight">
                                {{ formatCurrency(hasDiscount(room) ? finalPrice(room) : room.price_per_night) }}
                                <span class="text-[11px] font-medium text-slate-400">/ noche</span>
                            </p>
                        </div>
                        <span class="text-xs font-semibold text-sky-600 group-hover:text-sky-700">
                            Ver detalle <i class="fa-solid fa-arrow-right text-[10px]"></i>
                        </span>
                    </div>
                </div>
            </router-link>
        </div>

        <div v-if="hasMoreRooms" class="mt-8 text-center">
            <button
                type="button"
                @click="loadMore"
                class="inline-flex items-center gap-2 rounded-xl bg-sky-600 px-5 py-2.5 text-sm font-semibold text-white shadow-sm transition-colors hover:bg-sky-700"
            >
                <i class="fa-solid fa-circle-plus"></i>
                Cargar más habitaciones
                <span class="text-xs font-normal text-sky-100">({{ totalRooms - visibleCount }} restantes)</span>
            </button>
        </div>
        </template>
    </section>
</template>
