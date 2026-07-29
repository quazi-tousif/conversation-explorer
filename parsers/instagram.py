from models.share import Share
from models.media import Media
from models.reaction import Reaction
from models.message_type import MessageType

from utils.message_classifier import MessageClassifier

from utils.encoding import fix_text
import json
from datetime import datetime

from models.conversation import Conversation
from models.message import Message

from pathlib import Path

from models.export import InstagramExport

from utils.spotify_metadata import SpotifyMetadataFetcher

class InstagramParser:
    classifier = MessageClassifier()
    spotify_fetcher = SpotifyMetadataFetcher()

    def detect_share_platform(self, url: str) -> str:

        url = url.lower()

        if "spotify" in url:
            return "Spotify"

        if "youtube" in url or "youtu.be" in url:
            return "YouTube"

        if "instagram.com/reel" in url:
            return "Instagram Reel"

        if "instagram.com/p/" in url:
            return "Instagram Post"

        if "instagram.com/stories" in url:
            return "Instagram Story"

        if "giphy" in url:
            return "GIF"

        if "github" in url:
            return "GitHub"

        if "reddit" in url:
            return "Reddit"

        return "Unknown"


    def parse_share(self, item):

        share = item.get("share")

        if not share:
            return None

        url = share.get("link")

        share_object = Share(
            platform=self.detect_share_platform(url or ""),
            url=url,
            raw_data=share
        )

        text = share.get("share_text")

        if text:

            parts = [
                part.strip()
                for part in fix_text(text).split("·")
            ]

            if len(parts) >= 2:
                share_object.creator = parts[0]
                share_object.title = parts[1]

        # Fetch additional metadata for Spotify shares
        if (
            share_object.platform == "Spotify"
            and url
        ):

            metadata = self.spotify_fetcher.fetch(url)

            if metadata:

                share_object.title = (
                    metadata.get("title")
                    or metadata.get("name")
                    or share_object.title
                )

                artists = metadata.get("artists", [])

                if artists:
                    share_object.creator = ", ".join(
                        artists
                    )

        return share_object


    def parse_media(self, item):

        media = []

        media_map = {
            "photos": "Photo",
            "videos": "Video",
            "audio_files": "Audio"
        }

        for key, media_type in media_map.items():

            for obj in item.get(key, []):

                media.append(

                    Media(
                        media_type=media_type,
                        uri=obj["uri"],
                        creation_timestamp=obj.get(
                            "creation_timestamp"
                        )
                    )

                )

        return media


    def parse_reactions(self, item):

        reactions = []

        for reaction in item.get("reactions", []):

            reactions.append(

                Reaction(
                    actor=fix_text(
                        reaction["actor"]
                    ),
                    emoji=fix_text(
                        reaction["reaction"]
                    )
                )

            )

        return reactions
    

    def load_json(self, file_path: str) -> Conversation:

        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        participants = [
            fix_text(participant["name"])
            for participant in data["participants"]
        ]

        conversation = Conversation(
            title=fix_text(data["title"]),
            participants=participants,
            thread_path=data.get("thread_path", ""),
            is_still_participant=data.get(
                "is_still_participant",
                True
            ),
            magic_words=data.get("magic_words", [])
        )

        for item in reversed(data["messages"]):

            share = self.parse_share(item)

            media = self.parse_media(item)

            reactions = self.parse_reactions(item)

            message_type = MessageType.TEXT

            if share:
                message_type = MessageType.SHARE

            elif media:

                first = media[0].media_type

                if first == "Photo":
                    message_type = MessageType.IMAGE

                elif first == "Video":
                    message_type = MessageType.VIDEO

                elif first == "Audio":
                    message_type = MessageType.AUDIO

            message = Message(
                sender=fix_text(item["sender_name"]),
                timestamp=datetime.fromtimestamp(
                    item["timestamp_ms"] / 1000
                ),
                text=fix_text(item.get("content")),
                message_type=message_type,
                share=share,
                media=media,
                reactions=reactions
            )

            message.message_category = (
                self.classifier.classify(message)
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