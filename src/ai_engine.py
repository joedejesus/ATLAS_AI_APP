"""Este módulo carga modelos locales y genera respuestas."""

import os
import time

from transformers import AutoTokenizer, AutoModelForCausalLM

from config import obtener_modelo_activo, obtener_ruta_modelo_activo, obtener_max_new_tokens
from historial import registrar_conversacion
from ui import mostrar_estado, mostrar_aviso_historial


class MotorAtlasAI:

    def __init__(self):
        ruta_modelo = obtener_ruta_modelo_activo()

        if not os.path.exists(ruta_modelo):
            raise FileNotFoundError("El modelo activo no está descargado.")

        self.hf_id = obtener_modelo_activo()
        self.max_new_tokens = obtener_max_new_tokens()

        mostrar_estado("cargando_tokenizador")
        self.tokenizer = AutoTokenizer.from_pretrained(ruta_modelo)

        mostrar_estado("cargando_modelo")
        self.modelo = AutoModelForCausalLM.from_pretrained(ruta_modelo)

        mostrar_estado("carga_completada")

    def crear_entradas(self, mensaje_usuario):
        if getattr(self.tokenizer, "chat_template", None):
            mensajes = [{"role": "user", "content": mensaje_usuario}]
            return self.tokenizer.apply_chat_template(
                mensajes,
                add_generation_prompt=True,
                return_tensors="pt",
                return_dict=True
            )
        return self.tokenizer(mensaje_usuario, return_tensors="pt")

    def generar_respuesta(self, mensaje_usuario):
        inicio = time.time()
        entradas = self.crear_entradas(mensaje_usuario)
        salida = self.modelo.generate(**entradas, max_new_tokens=self.max_new_tokens)

        longitud_prompt = entradas["input_ids"].shape[1]
        respuesta = self.tokenizer.decode(salida[0][longitud_prompt:], skip_special_tokens=True)
        respuesta = respuesta.strip()
        tiempo = round(time.time() - inicio, 2)

        try:
            registrar_conversacion(
                hf_id=self.hf_id,
                pregunta=mensaje_usuario,
                respuesta=respuesta,
                tiempo=tiempo,
                max_new_tokens=self.max_new_tokens
            )
        except Exception:
            mostrar_aviso_historial()

        return respuesta, tiempo

