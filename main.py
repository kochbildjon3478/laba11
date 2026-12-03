"""Лабораторная работа № 11 — Streamer для Git Flow и CI."""

class Streamer:
    def __init__(self, nick, subscribers):
        self.nick = nick
        self.donates = []
        self.subscribers = subscribers

    def add_donate(self, amount):
        if amount < 0:
            raise ValueError("Донат не может быть отрицательным.")
        self.donates.append(amount)

    def total_donates(self):
        total = 0
        for donate in self.donates:
            total += donate
        return total

    def average_donate(self):
        if len(self.donates) == 0:
            return 0
        return self.total_donates() / len(self.donates)


def print_stats(streamer):
    print(f"Стример: {streamer.nick}")
    print(
        f"Донатов: {len(streamer.donates)}, сумма: {streamer.total_donates()}, "
        f"средний: {streamer.average_donate():.1f}"
    )
    print(f"Подписчиков: {streamer.subscribers}")


def is_popular(streamer):
    return streamer.subscribers > 1000


def main():
    # Данные заданы в коде: GitHub Actions не должен ждать input().
    streamer = Streamer("ShadowStorm", 1500)
    streamer.add_donate(100)
    streamer.add_donate(250)
    streamer.add_donate(50)
    print_stats(streamer)
    print("Популярен:", is_popular(streamer))


if __name__ == "__main__":
    main()
