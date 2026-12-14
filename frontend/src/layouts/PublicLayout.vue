<script setup>
import { computed, onMounted, ref } from 'vue'
import { fetchConfig } from '@/services/configService'

const site = ref({});
const isLoding = ref(true);
const mobileMenuOpen = ref(false);

const base = import.meta.env.VITE_BACKEND_URL || '';

//Menu de respaldo alineado a mis rutas del router en caso de que site.menu no venga definido
const menuItems = computed(() => {
    if(site.value?.menu?.length){
        return site.value.menu;
    }
    return[
        {title: 'Inicio', path: ''},
        {title: 'Habitaciones', path: '/rooms'},
        {title: 'Galeria', path: '/gallery'}
    ];
});

const logoUrl = computed(() => {
    const logo = site.value?.logo_url;
    if (!logo) return '';
    if (logo.startsWith('http')) return logo;
    return `${base}${logo}`;
});

const resolveSocialIcon = (icon) => {
    if(!icon) return 'fa-solid fa-globe';
    if(!icon.startsWith('fa-')) return icon;
    const map = {
        'bi-facebook': 'fa-brands fa-facebook-f',
        'bi-instagram': 'fa-brands fa-instagram',
        'bi-whatsapp': 'fa-brands fa-whatsapp',
        'bi-twiter': 'fa-brands fa-x-twiter',
        'bi-youtube': 'fa-brands fa-youtube',
    };
    return map[icon] || 'fa-solid fa-globe';
}

// Redes sociales del footer: si el admin no ha registrado ninguna,
// se muestran los enlaces generales a cada red social.
const socialLinks = computed(() => {
    const configured = (site.value?.social_networks || []).filter((network) => network?.url);

    if (configured.length) {
        return configured.map((network) => ({
            name: network.name || 'Red social',
            url: network.url,
            icon: resolveSocialIcon(network.icon),
            classes: 'bg-slate-800 hover:bg-sky-600',
        }));
    }

    return [
        {
            name: 'Facebook',
            url: 'https://www.facebook.com/',
            icon: 'fa-brands fa-facebook-f',
            classes: 'bg-[#1877F2] hover:bg-[#0f66d0]',
        },
        {
            name: 'WhatsApp',
            url: 'https://web.whatsapp.com/',
            icon: 'fa-brands fa-whatsapp',
            classes: 'bg-[#25D366] hover:bg-[#1ebe57]',
        },
        {
            name: 'Instagram',
            url: 'https://www.instagram.com/',
            icon: 'fa-brands fa-instagram',
            classes: 'bg-gradient-to-tr from-[#f9ce34] via-[#ee2a7b] to-[#6228d7] hover:opacity-90',
        },
    ];
});

// Convierte el enlace guardado en configuración a una URL que sí se puede embeber
const mapSrc = computed(() => {
    const raw = (site.value?.google_maps_embed || '').trim();

    if (raw) {
        // Si guardaron el iframe completo, extraemos el src
        const iframeMatch = raw.match(/src=["']([^"']+)["']/i);
        const url = iframeMatch ? iframeMatch[1] : raw;

        // Si ya es una URL embebible, se usa tal cual
        if (url.includes('/maps/embed') || url.includes('output=embed')) {
            return url;
        }

        // Si es un enlace normal de Google Maps, se agrega output=embed
        if (url.includes('google.com/maps') || url.includes('maps.google.com')) {
            return `${url}${url.includes('?') ? '&' : '?'}output=embed`;
        }
    }

    // Si no hay enlace válido, se usa la dirección registrada
    if (site.value?.address) {
        return `https://www.google.com/maps?q=${encodeURIComponent(site.value.address)}&z=16&output=embed`;
    }

    return '';
});

const mapLink = computed(() => {
    if (site.value?.address) {
        return `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(site.value.address)}`;
    }
    return site.value?.google_maps_embed || '';
});

onMounted (async() => {
    try{
        site.value = await fetchConfig();
    } catch (error){
        console.log('Error al cargar configuracion global:', error);
    } finally {
        isLoding.value = false;
    }
});
</script>

<template>
  <div class="flex flex-col min-h-screen bg-slate-50 text-slate-800">
    <!-- NAVBAR -->
    <header class="sticky top-0 z-50 bg-slate-900 text-white shadow-md">
      <nav class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16">
          <!-- Brand / Logo -->
          <router-link
            to="/"
            class="flex items-center gap-3 text-white hover:opacity-90 transition-opacity"
            @click="mobileMenuOpen = false"
          >
            <img
              v-if="site.logo_url"
              :src="logoUrl"
              alt="Logo"
              class="h-10 w-10 object-contain rounded"
            />
            <div
              v-else
              class="h-10 w-10 rounded bg-sky-600 flex items-center justify-center text-white font-bold"
            >
              <i class="fa-solid fa-hotel"></i>
            </div>
            <span class="font-bold text-lg tracking-wide">
              {{ site.hotel_name || 'Cargando...' }}
            </span>
          </router-link>


          <!-- Enlaces Desktop -->
          <div class="hidden md:flex items-center gap-6">
            <router-link
              v-for="item in menuItems"
              :key="item.path"
              :to="item.path"
              class="text-sm font-medium text-slate-300 hover:text-white transition-colors py-1"
              exact-active-class="!text-white font-semibold border-b-2 border-sky-400"
            >
              {{ item.title }}
            </router-link>


            <router-link
              to="/login"
              class="ml-2 inline-flex items-center gap-2 px-4 py-1.5 text-sm font-medium text-white border border-slate-500 rounded-lg hover:bg-sky-600 hover:border-sky-600 transition-colors"
            >
              <i class="fa-solid fa-right-to-bracket text-xs"></i>
              <span>Ingresar</span>
            </router-link>
          </div>


          <!-- Botón Menú Móvil -->
          <div class="md:hidden">
            <button
              type="button"
              @click="mobileMenuOpen = !mobileMenuOpen"
              class="inline-flex items-center justify-center p-2 rounded-md text-slate-300 hover:text-white hover:bg-slate-800 focus:outline-none"
              aria-label="Abrir menú principal"
            >
              <i :class="mobileMenuOpen ? 'fa-solid fa-xmark text-xl' : 'fa-solid fa-bars text-xl'"></i>
            </button>
          </div>
        </div>


        <!-- Menú Desplegable Móvil -->
        <div v-show="mobileMenuOpen" class="md:hidden pb-4 pt-2 border-t border-slate-800 space-y-1">
          <router-link
            v-for="item in menuItems"
            :key="item.path"
            :to="item.path"
            @click="mobileMenuOpen = false"
            class="block px-3 py-2 rounded-md text-base font-medium text-slate-300 hover:text-white hover:bg-slate-800"
            exact-active-class="bg-slate-800 !text-white font-semibold"
          >
            {{ item.title }}
          </router-link>


          <div class="pt-2 px-3">
            <router-link
              to="/login"
              @click="mobileMenuOpen = false"
              class="flex items-center justify-center gap-2 w-full px-4 py-2 text-sm font-medium text-white bg-sky-600 rounded-lg hover:bg-sky-500 transition-colors"
            >
              <i class="fa-solid fa-right-to-bracket"></i>
              <span>Ingresar</span>
            </router-link>
          </div>
        </div>
      </nav>
    </header>


    <!-- CONTENIDO DINÁMICO -->
    <main class="flex-grow">
      <router-view />
    </main>


    <!-- FOOTER -->
    <footer class="bg-slate-900 text-slate-300 pt-12 pb-6 mt-12">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 md:grid-cols-12 gap-8">
          <!-- Columna 1: Información del Hotel -->
          <div class="md:col-span-4">
            <h5 class="font-bold text-lg mb-3 text-sky-400">
              {{ site.hotel_name || 'Hotel' }}
            </h5>
            <p v-if="site.nit" class="text-xs text-slate-400 mb-2">
              NIT: {{ site.nit }}
            </p>
            <p class="text-sm text-slate-400 leading-relaxed">
              Disfruta de la mejor experiencia en Puerto Asís, conectando con la naturaleza y el confort.
            </p>


            <!-- Redes Sociales -->
            <div class="flex items-center gap-3 mt-4">
              <a
                v-for="social in socialLinks"
                :key="social.name"
                :href="social.url"
                target="_blank"
                rel="noopener noreferrer"
                :aria-label="social.name"
                :title="social.name"
                class="w-9 h-9 rounded-full flex items-center justify-center text-white shadow-sm transition-colors"
                :class="social.classes"
              >
                <i :class="social.icon"></i>
              </a>
            </div>
          </div>


          <!-- Columna 2: Contacto -->
          <div class="md:col-span-3">
            <h5 class="font-bold text-base text-white mb-3">Contacto</h5>
            <ul class="space-y-2.5 text-sm text-slate-400">
              <li v-if="site.address" class="flex items-start gap-2.5">
                <i class="fa-solid fa-location-dot text-sky-400 mt-1"></i>
                <span>{{ site.address }}</span>
              </li>
              <li v-if="site.phone" class="flex items-center gap-2.5">
                <i class="fa-solid fa-phone text-sky-400"></i>
                <span>{{ site.phone }}</span>
              </li>
              <li v-if="site.email" class="flex items-center gap-2.5">
                <i class="fa-solid fa-envelope text-sky-400"></i>
                <span class="break-all">{{ site.email }}</span>
              </li>
              <li v-if="site.check_in_time || site.check_out_time" class="pt-2 text-xs text-slate-400 border-t border-slate-800">
                <i class="fa-regular fa-clock text-sky-400 mr-1"></i>
                Check-in: {{ site.check_in_time || '--:--' }} | Check-out: {{ site.check_out_time || '--:--' }}
              </li>
            </ul>
          </div>


          <!-- Columna 3: Ubicación -->
          <div class="md:col-span-5">
            <h5 class="font-bold text-base text-white mb-3">Ubicación</h5>
            <div class="relative rounded-lg overflow-hidden shadow-md bg-slate-800 h-48">
              <iframe
                v-if="mapSrc"
                :src="mapSrc"
                class="w-full h-full border-0"
                allowfullscreen=""
                loading="lazy"
                referrerpolicy="no-referrer-when-downgrade"
                title="Ubicación del hotel"
              ></iframe>
              <div
                v-else
                class="w-full h-full flex flex-col items-center justify-center text-slate-400 text-sm gap-2"
              >
                <i class="fa-solid fa-map-location-dot text-2xl text-slate-500"></i>
                <span>Mapa no disponible</span>
              </div>

              <!-- Lugar registrado -->
              <a
                v-if="site.address"
                :href="mapLink"
                target="_blank"
                rel="noopener noreferrer"
                class="absolute inset-x-0 bottom-0 flex items-center gap-2 bg-slate-900/85 px-3 py-2 text-xs text-white hover:bg-slate-900 transition-colors"
                :title="`Ver ${site.address} en Google Maps`"
              >
                <i class="fa-solid fa-location-dot text-sky-400"></i>
                <span class="truncate">{{ site.address }}</span>
                <i class="fa-solid fa-arrow-up-right-from-square ml-auto text-[10px] text-slate-300"></i>
              </a>
            </div>
          </div>
        </div>


        <hr class="my-6 border-slate-800" />


        <p class="text-center text-xs text-slate-500">
          © {{ new Date().getFullYear() }} {{ site.hotel_name || 'Todos los derechos reservados' }}. Todos los derechos reservados.
        </p>
      </div>
    </footer>
  </div>
</template>