class Comment:
    def __init__(self, text: str, author: str):
        self.text = text
        self.author = author
        self.replies = []
        self.is_deleted = False

    def add_reply(self, reply):
        self.replies.append(reply)

    def remove_reply(self):
        self.text = "Цей коментар було видалено."
        self.is_deleted = True

    def display(self, indent=0):
        prefix = " " * 4 * indent

        if self.is_deleted:
            print(f"{prefix}{self.text}")
        else:
            print(f"{prefix}{self.author}: {self.text}")

        for reply in self.replies:
            reply.display(indent + 1)


if __name__ == "__main__":
    root_comment = Comment("Яка чудова книга!", "Бодя")
    reply1 = Comment("Книга повне розчарування :(", "Андрій")
    reply2 = Comment("Що в ній чудового?", "Марина")
    reply3 = Comment("Ви хто такі?", "Остап")

    root_comment.add_reply(reply1)
    root_comment.add_reply(reply2)
    root_comment.add_reply(reply3)

    reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
    reply1.add_reply(reply1_1)
    reply3_1 = Comment("А ти хто такий?", "Марина")
    reply3.add_reply(reply3_1)
    reply3_1_1 = Comment("Розвели тут срач, ідіть краще працювати!", "Остап")
    reply3_1.add_reply(reply3_1_1)

    reply1.remove_reply()

    print("=== Коментарі ===")
    root_comment.display()
