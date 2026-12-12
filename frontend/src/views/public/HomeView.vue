<script setup>
import { computed, onMounted, ref } from 'vue';
import { fetchRooms } from '@/services/roomService';
import { fetchConfig } from '@/services/configService';

const backendUrl = import.meta.env.VITE_BACKEND_URL || "http://127.0.0.1:8000";

const rooms = ref([]);
const site = ref({});
const isLoading = ref(false);
const errorMessage = ref("");

const promoRooms = computed(() =>
    (rooms.value || []).filter((room) => Number(room.discount_percent) > 0)
);

const getImageUrl = (path) => {
    if (!path) return "";
    if (path.startsWith("http")) return path;
    return `${backendUrl}${path}`;
};

const heroImage = computed(() => {
    const roomWithImage = (rooms.value || []).find((room) => room.images && room.images.length > 0);
    if (roomWithImage) return getImageUrl(roomWithImage.images[0]);
    return `${backendUrl}/static/images/hotel_suite.jpg`;
});

const formatCurrency = (value) => {
    return new Intl.NumberFormat("es-CO", {
        style: "currency",
        currency: "COP",
        maximumFractionDigits: 0,
    }).format(Number(value || 0));
};

const finalPrice = (room) => {
    const price = Number(room.price_per_night || 0);
    const discount = Number(room.discount_percent || 0);
    return Math.round(price * (100 - discount) / 100);
};

const loadHome = async () => {
    isLoading.value = true;
    errorMessage.value = "";
    try {
        const [roomsData, configData] = await Promise.all([
            fetchRooms(),
            fetchConfig().catch(() => null),
        ]);
        rooms.value = roomsData;
        if (configData) site.value = configData;
    } catch (error) {
        errorMessage.value = error.response?.data?.detail || "No se pudieron cargar las promociones.";
    } finally {
        isLoading.value = false;
    }
};

onMounted(loadHome);
</script>

<template>
    <!-- HERO -->
    <section class="relative isolate overflow-hidden bg-slate-900">
        <img
            :src="heroImage"
            alt="Hotel"
            class="absolute inset-0 h-full w-full object-cover opacity-40"
        />
        <div class="absolute inset-0 bg-gradient-to-r from-slate-950/95 via-slate-900/75 to-slate-900/30"></div>

        <div class="relative max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-16 sm:py-24">
            <div class="max-w-2xl">
                <span class="inline-flex items-center gap-2 rounded-full border border-white/20 bg-white/10 px-3 py-1 text-xs font-semibold text-sky-200 backdrop-blur">
                    <i class="fa-solid fa-star text-[10px]"></i>
                    {{ site.hotel_name || 'ADSO Hotel' }}
                </span>

                <h1 class="mt-5 text-3xl sm:text-5xl font-bold leading-tight text-white">
                    Tu descanso perfecto en
                    <span class="text-sky-400">Puerto Asís</span>
                </h1>

                <p class="mt-4 max-w-xl text-sm sm:text-base leading-relaxed text-slate-200">
                    Habitaciones cómodas, atención cercana y el mejor ambiente para disfrutar tu viaje.
                    Reserva fácil y vive una estadía inolvidable.
                </p>

                <div class="mt-7 flex flex-wrap gap-3">
                    <router-link
                        to="/rooms"
                        class="inline-flex items-center gap-2 rounded-lg bg-sky-600 px-5 py-2.5 text-sm font-semibold text-white shadow-lg shadow-sky-900/30 hover:bg-sky-500 transition-colors"
                    >
                        <i class="fa-solid fa-bed"></i>
                        <span>Ver habitaciones</span>
                    </router-link>
                    <a
                        href="#promociones"
                        class="inline-flex items-center gap-2 rounded-lg border border-white/30 bg-white/5 px-5 py-2.5 text-sm font-semibold text-white backdrop-blur hover:bg-white/15 transition-colors"
                    >
                        <i class="fa-solid fa-tags"></i>
                        <span>Ver promociones</span>
                    </a>
                </div>

                <div class="mt-8 flex flex-wrap items-center gap-x-6 gap-y-2 text-xs text-slate-200">
                    <span class="inline-flex items-center gap-2">
                        <i class="fa-regular fa-clock text-sky-400"></i>
                        Check-in: {{ site.check_in_time || '15:00' }}
                    </span>
                    <span class="inline-flex items-center gap-2">
                        <i class="fa-regular fa-clock text-sky-400"></i>
                        Check-out: {{ site.check_out_time || '11:00' }}
                    </span>
                    <span class="inline-flex items-center gap-2">
                        <i class="fa-solid fa-location-dot text-sky-400"></i>
                        Puerto Asís, Putumayo
                    </span>
                </div>
            </div>
        </div>
    </section>

    <!-- PROMOCIONES -->
    <section id="promociones" class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8 scroll-mt-20">
        <div class="mb-6">
            <h2 class="text-xl sm:text-2xl font-bold text-slate-800">Habitaciones en promoción</h2>
            <p class="text-sm text-slate-500 mt-1">
                Aprovecha nuestros descuentos especiales y vive una estadía inolvidable.
            </p>
        </div>

        <div v-if="isLoading" class="flex flex-col items-center justify-center py-20 text-slate-500">
            <i class="fa-solid fa-circle-notch fa-spin text-3xl text-sky-600 mb-3"></i>
            <p class="text-sm font-medium">Cargando promociones...</p>
        </div>

        <div v-else-if="errorMessage" class="rounded-2xl bg-white border border-slate-100 p-8 text-center shadow-sm">
            <p class="text-sm text-rose-600">{{ errorMessage }}</p>
        </div>

        <div
            v-else-if="promoRooms.length === 0"
            class="rounded-2xl bg-white border border-slate-100 p-12 text-center shadow-sm"
        >
            <div class="mx-auto mb-3 flex h-14 w-14 items-center justify-center rounded-full bg-slate-100 text-slate-400 text-2xl">
                <i class="fa-solid fa-tags"></i>
            </div>
            <p class="text-sm text-slate-500">Por ahora no hay habitaciones en promoción.</p>
        </div>

        <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
            <router-link
                v-for="room in promoRooms"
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

                    <span class="absolute top-2.5 left-2.5 rounded-full bg-rose-600 px-2.5 py-0.5 text-[11px] font-bold text-white shadow">
                        -{{ room.discount_percent }}%
                    </span>
                </div>

                <div class="flex flex-col flex-grow p-4">
                    <h3 class="text-base font-bold text-slate-800 capitalize">
                        {{ room.type }}
                        <span class="text-slate-400 font-semibold"># {{ room.room_number }}</span>
                    </h3>

                    <p class="mt-1.5 text-xs text-slate-500 line-clamp-2">
                        {{ room.description || "Una habitación cómoda y acogedora para descansar." }}
                    </p>

                    <p class="mt-1.5 text-[11px] text-slate-400">
                        <i class="fa-solid fa-user-group mr-1"></i>
                        Hasta {{ room.capacity }} {{ room.capacity === 1 ? "persona" : "personas" }}
                    </p>

                    <div class="mt-3 flex items-end justify-between border-t border-slate-100 pt-3">
                        <div>
                            <p class="text-[11px] text-slate-400 line-through">
                                {{ formatCurrency(room.price_per_night) }}
                            </p>
                            <p class="text-lg font-bold text-sky-700 leading-tight">
                                {{ formatCurrency(finalPrice(room)) }}
                                <span class="text-[11px] font-medium text-slate-400">/ noche</span>
                            </p>
                        </div>
                        <span class="text-xs font-semibold text-sky-600 group-hover:text-sky-700">
                            Ver más <i class="fa-solid fa-arrow-right text-[10px]"></i>
                        </span>
                    </div>
                </div>
            </router-link>
        </div>
    </section>
</template>
