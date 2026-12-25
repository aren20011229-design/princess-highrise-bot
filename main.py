import os

from highrise import BaseBot, User
from highrise.__main__ import BotDefinition, main


class PrincessMusicBot(BaseBot):
    async def on_start(self, session_metadata: dict) -> None:
        print("Princess Music Bot connected.")

        await self.highrise.chat(
            "Merhaba! Komutları görmek için !yardım yazın."
        )

    async def on_chat(self, user: User, message: str) -> None:
        command = message.strip().lower()

        if command in ["!merhaba", "merhaba", "selam"]:
            await self.highrise.chat(
                f"Merhaba {user.username}!"
            )

        elif command in ["!yardım", "!yardim", "!help"]:
            await self.highrise.chat(
                "Komutlar: !merhaba, !çal, !durdur, "
                "!sıradaki, !şarkı, !istek [şarkı adı], !yardım"
            )

        elif command in ["!çal", "!cal", "!play"]:
            await self.highrise.chat(
                "Müzik sistemi henüz bağlanmadı."
            )

        elif command in ["!durdur", "!dur", "!stop"]:
            await self.highrise.chat(
                "Durdurma komutu alındı."
            )

        elif command in ["!sıradaki", "!siradaki", "!next"]:
            await self.highrise.chat(
                "Sıradaki şarkı sistemi henüz aktif değil."
            )

        elif command in ["!şarkı", "!sarki", "!now"]:
            await self.highrise.chat(
                "Şu anda çalan bir şarkı yok."
            )

        elif command.startswith("!istek "):
            song = message[len("!istek "):].strip()
            if song:
                await self.highrise.chat(
                    f"Şarkı isteği alındı: {song}"
                )
            else:
                await self.highrise.chat(
                    "Kullanım: !istek şarkı adı"
                )


if __name__ == "__main__":
    room_id = os.environ["HIGHRISE_ROOM_ID"]
    bot_token = os.environ["HIGHRISE_BOT_TOKEN"]

    definitions = [
        BotDefinition(PrincessMusicBot(), room_id, bot_token)
    ]
    main(definitions)
