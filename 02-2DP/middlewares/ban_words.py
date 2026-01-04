from aiogram import BaseMiddleware


class BannWordsMiddleware(BaseMiddleware):
	async def __call__(self, handler, event, data):
		if event.text in ['придурок', 'дурачек', 'нигер']:
			await event.answer('Вынесено предупреждение!')
			return

		return await handler(event, data)



# 1. Пользователь вводит команду /vip
# 2. Событие перехватывает middleware
# 3. Проверяет есть ли пользователь в БД как оплативший
# 4. Если да, то мидлвейр разрешает выполнить какой нибудь платный хендлер (в данном случае /vip)


# 1. Пользователь вводит команду /key
# 2. Событие перехватывает middleware
# 3. Проверяет есть ли пользователь в БД как оплативший
# 4. Если да, то мидлвейр разрешает выполнить какой нибудь платный хендлер (в данном случае /key)



