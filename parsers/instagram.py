import json
from datetime import datetime

from models.conversation import Conversation
from models.message import Message

from pathlib import Path

from models.export import InstagramExport

class InstagramParser:

    def load_json(self, file_path: str) -> Conversation:

        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        participants = [
            participant["name"]
            for participant in data["participants"]
        ]

        conversation = Conversation(
            title=data["title"],
            participants=participants,
            thread_path=data.get("thread_path", ""),
            is_still_participant=data.get(
                "is_still_participant",
                True
            ),
            magic_words=data.get("magic_words", [])
        )

        for item in reversed(data["messages"]):

            message = Message(
                sender=item["sender_name"],
                timestamp=datetime.fromtimestamp(
                    item["timestamp_ms"] / 1000
                ),
                text=item.get("content"),
                links=[],
                attachments=[]
            )

            conversation.add_message(message)

        return conversation

    def load_conversation(self, conversation_folder: str) -> Conversation:

        conversation_path = Path(conversation_folder)

        json_files = sorted(
            conversation_path.glob("message_*.json")
        )

        merged_conversation = None

        for json_file in json_files:

            partial = self.load_json(str(json_file))

            if merged_conversation is None:
                merged_conversation = partial
            else:
                merged_conversation.messages.extend(
                    partial.messages
                )

        merged_conversation.messages.sort(
            key=lambda message: message.timestamp
        )

        return merged_conversation


    def load_export(self, export_folder: str) -> InstagramExport:

        export = InstagramExport()

        inbox = Path(export_folder)

        for conversation_folder in inbox.iterdir():

            if not conversation_folder.is_dir():
                continue

            conversation = self.load_conversation(
                str(conversation_folder)
            )

            export.add_conversation(conversation)

        return export