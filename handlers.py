from storage import users, save_users
from keyboard import markup
from quest import scenes, get_keyboard

async def start(update, context):
    user_id = str(update.message.from_user.id)

    if user_id not in users:
        await update.message.reply_text(
            "Привет. Помнишь как тебя зовут?"
        )

        context.user_data["awaiting_name"] = True
        return

    scene_id = users[user_id]["current_scene"]
    await update.message.reply_text(
        scenes[scene_id]["text"],
        reply_markup=get_keyboard(scene_id)
    )


async def register_name(update, context):
    user_id = str(update.message.from_user.id)

    if not context.user_data.get("awaiting_name"):
        return

    name = update.message.text.strip()
    context.user_data["awaiting_name"] = False

    users[user_id] = {
        "name": name,
        "current_scene": "start",
        "inventory": [],
        "points": 0
    }
    save_users()

    await update.message.reply_text(
        f"Поздравляю, {name}. Ты очнулся на Марсе.",
        reply_markup=get_keyboard("start")
    )
    print(f"Новый юзер: {name} (ID: {user_id})")


async def help_command(update, context):
    await update.message.reply_text(
        "Игра представляет собой простенький квест, в котором ты очнулся на базе на Марсе! Надо предпринять что-то, чтобы выжить!\nКоманды:\n/start — начать квест\n/status — состояние\n/reset — сбросить все",
        reply_markup=markup
    )


async def status(update, context):
    user_id = str(update.message.from_user.id)

    if user_id not in users:
        await update.message.reply_text("Ты ещё не начал игру. Жми /start")
        return

    u = users[user_id]
    txt = (
        f"Имя: {u['name']}\n"
        f"Локация: {u['current_scene']}\n"
        f"Инвентарь: {u['inventory']}\n"
        f"Очки: {u['points']}"
    )
    await update.message.reply_text(txt, reply_markup=markup)


async def reset(update, context):
    user_id = str(update.message.from_user.id)
    if user_id in users:
        del users[user_id]
        save_users()

    await update.message.reply_text("Прогресс сброшен. Жми /start чтобы начать заново", reply_markup=markup)


async def echo(update, context):
    user_id = str(update.message.from_user.id)
    msg = update.message.text

    if context.user_data.get("awaiting_name"):
        return await register_name(update, context)

    if user_id not in users:
        await update.message.reply_text("Сначала /start")
        return

    scene_id = users[user_id]["current_scene"]
    scene = scenes[scene_id]

    if msg not in scene["options"]:
        await update.message.reply_text(
            "Такого варианта нет. Выбери из предложенных.",
            reply_markup=get_keyboard(scene_id)
        )
        return

    next_scene = scene["options"][msg]
    users[user_id]["current_scene"] = next_scene

    if next_scene == "radio_taken":
        if "radio" not in users[user_id]["inventory"]:
            users[user_id]["inventory"].append("radio")

    if next_scene == "battery_taken":
        if "battery" not in users[user_id]["inventory"]:
            users[user_id]["inventory"].append("battery")

    elif scene == "outside":
      if msg == "Осмотреть марсоход":
        users[user_id]["current_scene"] = "rover"
      elif msg == "Вернуться на базу":
        users[user_id]["current_scene"] = "start"
      elif msg == "Исследовать кратер":
        users[user_id]["current_scene"] = "crater_ending"

    save_users()

    await update.message.reply_text(
        scenes[next_scene]["text"],
        reply_markup=get_keyboard(next_scene)
    )
