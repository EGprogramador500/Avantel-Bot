import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import threading
from config import TOKEN
import sga, activaciones, atipicas, supervisores

bot = telebot.TeleBot(TOKEN)

# Diccionario para guardar los temporizadores por usuario
timers = {} 

# 🔹 Función para enviar el menú principal
def get_menu_principal():
    keyboard = InlineKeyboardMarkup()
    keyboard.add(InlineKeyboardButton("📄 Plantillas SGA", callback_data='menu_sga'))
    keyboard.add(InlineKeyboardButton("⚙️ Activaciones", callback_data='menu_activaciones'))
    keyboard.add(InlineKeyboardButton("⚠️ Atípicas", callback_data='menu_atipicas'))
    keyboard.add(InlineKeyboardButton("🧑‍💼 Supervisores", callback_data='menu_supervisores'))
    return keyboard

def enviar_menu_principal(chat_id, mensaje="Bienvenido a tu Asistente Virtual Avantel 🙌🏻\nSeleccione una opción:"):
    bot.send_message(chat_id, mensaje, reply_markup=get_menu_principal())


# 🔹 Acción al terminar el tiempo
def finalizar_interaccion(chat_id):
    bot.send_message(chat_id, "⏰ Tiempo finalizado. Volviendo al menú principal...")
    enviar_menu_principal(chat_id)
    # 🔹 Eliminamos el temporizador viejo del diccionario
    timers.pop(chat_id, None)

# 🔹 Reiniciar temporizador de un chat
def reiniciar_timer(chat_id):
    if chat_id in timers:
        try:
            timers[chat_id].cancel()
        except:
            pass
        timers.pop(chat_id, None)

    t = threading.Timer(15.0, finalizar_interaccion, args=[chat_id])
    timers[chat_id] = t
    t.start()

# 🔹 Inicio con /start
@bot.message_handler(commands=["start"])
def send_welcome(message):
    enviar_menu_principal(message.chat.id)
    reiniciar_timer(message.chat.id)

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):

    chat_id = call.message.chat.id
    reiniciar_timer(chat_id)

    if call.data == "menu_sga":
        keyboard = InlineKeyboardMarkup()
        keyboard.add(InlineKeyboardButton("1️⃣ Llegada", callback_data='sga_llegada'))
        keyboard.add(InlineKeyboardButton("2️⃣ Recableado", callback_data='sga_recableado'))
        keyboard.add(InlineKeyboardButton("3️⃣ Costo/Cambio", callback_data='sga_costo'))
        keyboard.add(InlineKeyboardButton("4️⃣ Reporte PEXT", callback_data='sga_pext'))
        keyboard.add(InlineKeyboardButton("5️⃣ Finalización", callback_data='sga_finalizacion'))
        keyboard.add(InlineKeyboardButton("🔙 Volver al menú", callback_data='volver_menu'))
        bot.edit_message_text("📄 Plantillas SGA disponibles:", chat_id, call.message.message_id, reply_markup=keyboard)

    elif call.data == "menu_activaciones":
        keyboard = InlineKeyboardMarkup()
        keyboard.add(InlineKeyboardButton("1️⃣ ONT", callback_data='activ_ont'))
        keyboard.add(InlineKeyboardButton("2️⃣ CTO", callback_data='activ_cto'))
        keyboard.add(InlineKeyboardButton("3️⃣ Traslado", callback_data='activ_traslado'))
        keyboard.add(InlineKeyboardButton("4️⃣ Rematriculación", callback_data='activ_rematriculacion'))
        keyboard.add(InlineKeyboardButton("🔙 Volver al menú", callback_data='volver_menu'))
        bot.edit_message_text("⚙️ Plantillas Activaciones:", chat_id, call.message.message_id, reply_markup=keyboard)

    elif call.data == "menu_atipicas":
        keyboard = InlineKeyboardMarkup()
        keyboard.add(InlineKeyboardButton("1️⃣ Puerto de Baja", callback_data='atipica_puerto'))
        keyboard.add(InlineKeyboardButton("2️⃣ Splitter Cerrado", callback_data='atipica_splitter'))
        keyboard.add(InlineKeyboardButton("3️⃣ Cliente Desconectado", callback_data='atipica_desconectado'))
        keyboard.add(InlineKeyboardButton("4️⃣ Mesh", callback_data='atipica_mesh'))
        keyboard.add(InlineKeyboardButton("5️⃣ Teléfono", callback_data='atipica_telefono'))
        keyboard.add(InlineKeyboardButton("6️⃣ Winbox", callback_data='atipica_winbox'))
        keyboard.add(InlineKeyboardButton("🔙 Volver al menú", callback_data='volver_menu'))
        bot.edit_message_text("⚠️ Plantillas Atípicas:", chat_id, call.message.message_id, reply_markup=keyboard)

    elif call.data == "menu_supervisores":
        keyboard = InlineKeyboardMarkup()
        keyboard.add(InlineKeyboardButton("1️⃣ Supervisores", callback_data='sup_supervisores'))
        keyboard.add(InlineKeyboardButton("🔙 Volver al menú", callback_data='volver_menu'))
        bot.edit_message_text("🧑‍💼 Plantillas Supervisores:", chat_id, call.message.message_id, reply_markup=keyboard)

    elif call.data == "volver_menu":
        bot.edit_message_text(
            "Bienvenido a tu Asistente Virtual Avantel 🙌🏻\nSeleccione una opción:",
            chat_id,
            call.message.message_id,
            reply_markup=get_menu_principal()
        )

    # 📄 SGA
    elif call.data == "sga_llegada":
        bot.send_message(chat_id, sga.plantilla_llegada(), parse_mode="Markdown")
    elif call.data == "sga_recableado":
        bot.send_message(chat_id, sga.plantilla_recableado(), parse_mode="Markdown")
    elif call.data == "sga_costo":
        bot.send_message(chat_id, sga.plantilla_costo(), parse_mode="Markdown")
    elif call.data == "sga_pext":
        bot.send_message(chat_id, sga.plantilla_pext(), parse_mode="Markdown")
    elif call.data == "sga_finalizacion":
        bot.send_message(chat_id, sga.plantilla_finalizacion(), parse_mode="Markdown")

    # ⚙️ Activaciones
    elif call.data == "activ_ont":
        bot.send_message(chat_id, activaciones.plantilla_ont(), parse_mode="Markdown")
    elif call.data == "activ_cto":
        bot.send_message(chat_id, activaciones.plantilla_cto(), parse_mode="Markdown")
    elif call.data == "activ_traslado":
        bot.send_message(chat_id, activaciones.plantilla_traslado(), parse_mode="Markdown")
    elif call.data == "activ_rematriculacion":
        bot.send_message(chat_id, activaciones.plantilla_rematriculacion(), parse_mode="Markdown")

    # ⚠️ Atípicas
    elif call.data == "atipica_puerto":
        bot.send_message(chat_id, atipicas.plantilla_puerto(), parse_mode="Markdown")
    elif call.data == "atipica_splitter":
        bot.send_message(chat_id, atipicas.plantilla_splitter(), parse_mode="Markdown")
    elif call.data == "atipica_desconectado":
        bot.send_message(chat_id, atipicas.plantilla_desconectado(), parse_mode="Markdown")
    elif call.data == "atipica_mesh":
        bot.send_message(chat_id, atipicas.plantilla_mesh(), parse_mode="Markdown")
    elif call.data == "atipica_telefono":
        bot.send_message(chat_id, atipicas.plantilla_telefono(), parse_mode="Markdown")
    elif call.data == "atipica_winbox":
        bot.send_message(chat_id, atipicas.plantilla_winbox(), parse_mode="Markdown")

    # 🧑‍💼 Supervisores
    elif call.data == "sup_supervisores":
        bot.send_message(chat_id, supervisores.plantilla_supervisores(), parse_mode="Markdown")

bot.polling()
