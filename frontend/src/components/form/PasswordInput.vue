    <script setup>
import {ref, computed} from 'vue'

const props = defineProps({
    modelValue :{
        type: String,
        default:'',
    },
    placeholder: {
        type: String,
        default: '••••••••'
    },
    error:{
        type: String,
        default: ''
    },
    disable:{
        type: Boolean,
        default: false
    },
    disabled:{
        type: Boolean,
        default: false
    },
    required:{
        type: Boolean,
        default: false
    },
    autocomplete:{
        type: String,
        default: 'current-password'
    }
});

const emit = defineEmits(['update:modelValue'])
const visable = ref(false);
const isDisabled = computed(() => Boolean(props.disabled || props.disable));
const inputType = computed(() => (visable.value ? 'text': 'password'));
const icon = computed(() => (visable.value ? 'fa-solid fa-eye-slash': 'fa-solid fa-eye'))
const toggle = () => {
    if (!isDisabled.value){
        visable.value = !visable.value;
    }
};
const model = computed({
    get: () => props.modelValue,
    set: (v) => emit('update:modelValue', v),
});
</script>

<template>
    <div class="relative flex items-center text-slate-800">
        <input
            :type="inputType"
            :placeholder="placeholder"
            :disabled="isDisabled"
            :required="required"
            :autocomplete="autocomplete"
            v-model="model"
            class="w-full rounded-lg border px-3.5 py-2.5 text-sm placeholder:text-slate-400 transition-colors focus:outline-none focus:ring-2 disabled:bg-slate-100 disabled:cursor-not-allowed"
            :class="
                error
                    ? 'border-red-500 focus:ring-red-200'
                    : 'border-slate-300 focus:ring-sky-400'
            "
        />
        <button
            type="button"
            @click="toggle"
            :disabled="isDisabled"
            tabindex="-1"
            class="absolute right-0 inset-y-0 px-3.5 flex items-center text-slate-400 hover:text-slate-600 focus:outline-none disabled:opacity-50"
            aria-label="Mostrar u ocultar contraseña"
        >
            <i :class="icon"></i> 
        </button>
    </div>
    <p v-if="error" class="mt-1.5 text-xs text-red-600 flex items-center gap-1">
        <i class="fa-solid fa-circle-exclamation"></i>
        <span>{{ error }}</span>
    </p>
</template>