import tkinter as tk
from tkinter import filedialog
from tkinter import ttk

from parsers.instagram import InstagramParser
from analytics.session import SessionAnalyzer
from analytics.statistics import StatisticsEngine
from models.search_query import SearchQuery
from search.engine import SearchEngine


def main():

    parser = InstagramParser()
    analyzer = SessionAnalyzer()
    statistics_engine = StatisticsEngine()
    search_engine = SearchEngine()

    root = tk.Tk()

    root.title("Conversation Explorer")
    root.geometry("1100x700")

    # --------------------------------------------------
    # Title
    # --------------------------------------------------

    title = tk.Label(
        root,
        text="Conversation Explorer",
        font=("Arial", 24, "bold")
    )

    title.pack(pady=(15, 5))

    instruction_label = tk.Label(
        root,
        text="Select your Instagram export to begin",
        font=("Arial", 14)
    )

    instruction_label.pack(pady=5)

    # --------------------------------------------------
    # Export selection
    # --------------------------------------------------

    select_button = tk.Button(
        root,
        text="Select Instagram Export",
        font=("Arial", 12),
        width=25
    )

    select_button.pack(pady=5)

    selected_label = tk.Label(
        root,
        text="No export selected",
        font=("Arial", 12)
    )

    selected_label.pack(pady=5)

    # --------------------------------------------------
    # Main area
    # --------------------------------------------------

    main_frame = tk.Frame(root)

    main_frame.pack(
        fill=tk.BOTH,
        expand=True,
        padx=15,
        pady=10
    )

    # --------------------------------------------------
    # Left side - conversations
    # --------------------------------------------------

    conversations_frame = tk.LabelFrame(
        main_frame,
        text="Conversations",
        font=("Arial", 13, "bold"),
        padx=10,
        pady=10
    )

    conversations_frame.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=False
    )

    listbox = tk.Listbox(
        conversations_frame,
        width=42,
        height=25,
        font=("Arial", 11)
    )

    listbox.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=True
    )

    list_scrollbar = tk.Scrollbar(
        conversations_frame,
        orient=tk.VERTICAL,
        command=listbox.yview
    )

    list_scrollbar.pack(
        side=tk.RIGHT,
        fill=tk.Y
    )

    listbox.config(
        yscrollcommand=list_scrollbar.set
    )

    # --------------------------------------------------
    # Right side
    # --------------------------------------------------

    # --------------------------------------------------
    # Right side - scrollable
    # --------------------------------------------------

    right_container = tk.Frame(
        main_frame
    )

    right_container.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=True,
        padx=(15, 0)
    )

    right_canvas = tk.Canvas(
        right_container,
        highlightthickness=0
    )

    right_scrollbar = tk.Scrollbar(
        right_container,
        orient=tk.VERTICAL,
        command=right_canvas.yview
    )

    right_canvas.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=True
    )

    right_scrollbar.pack(
        side=tk.RIGHT,
        fill=tk.Y
    )

    right_canvas.configure(
        yscrollcommand=right_scrollbar.set
    )

    right_frame = tk.Frame(
        right_canvas
    )

    right_canvas_window = right_canvas.create_window(
        (0, 0),
        window=right_frame,
        anchor="nw"
    )


    def update_right_scroll_region(event=None):

        right_canvas.configure(
            scrollregion=right_canvas.bbox("all")
        )


    def resize_right_frame(event):

        right_canvas.itemconfig(
            right_canvas_window,
            width=event.width
        )


    right_frame.bind(
        "<Configure>",
        update_right_scroll_region
    )

    right_canvas.bind(
        "<Configure>",
        resize_right_frame
    )

    # --------------------------------------------------
    # Selected conversation
    # --------------------------------------------------

    selected_title = tk.Label(
        right_frame,
        text="No conversation selected",
        font=("Arial", 18, "bold")
    )

    selected_title.pack(
        anchor="w",
        pady=(0, 10)
    )

    # --------------------------------------------------
    # Statistics
    # --------------------------------------------------

    statistics_frame = tk.LabelFrame(
        right_frame,
        text="Statistics",
        font=("Arial", 13, "bold"),
        padx=10,
        pady=10
    )

    statistics_frame.pack(
        fill=tk.X,
        pady=(0, 15)
    )

    statistics_label = tk.Label(
        statistics_frame,
        text="Select a conversation to view statistics.",
        font=("Arial", 11),
        justify="left",
        anchor="w"
    )

    statistics_label.pack(
        anchor="w"
    )

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    search_frame = tk.LabelFrame(
        right_frame,
        text="Search",
        font=("Arial", 13, "bold"),
        padx=10,
        pady=10
    )

    search_frame.pack(
        fill=tk.X,
        pady=(0, 10)
    )

    search_type_label = tk.Label(
        search_frame,
        text="Search type:",
        font=("Arial", 11)
    )

    search_type_label.pack(
        side=tk.LEFT,
        padx=(0, 5)
    )

    search_type = ttk.Combobox(
        search_frame,
        values=[
            "Search Text",
            "Search Spotify Links",
            "Search Shared Links",
            "Search by Sender"
        ],
        state="readonly",
        width=22,
        font=("Arial", 11)
    )

    search_type.pack(
        side=tk.LEFT,
        padx=(0, 10)
    )

    search_type.current(0)

    shared_platform = ttk.Combobox(
        search_frame,
        values=[
            "Spotify",
            "YouTube",
            "Instagram Reel",
            "Instagram Post",
            "Instagram Story",
            "GIF",
            "GitHub",
            "Reddit",
            "Unknown"
        ],
        state="readonly",
        width=18,
        font=("Arial", 11)
    )

    # shared_platform.pack(
    #     side=tk.LEFT,
    #     padx=(0, 10)
    # )

    shared_platform.current(0)

    search_entry = tk.Entry(
        search_frame,
        font=("Arial", 11)
    )

    search_entry.pack(
        side=tk.LEFT,
        fill=tk.X,
        expand=True,
        padx=(0, 5)
    )

    search_button = tk.Button(
        search_frame,
        text="Search",
        font=("Arial", 11)
    )

    search_button.pack(
        side=tk.LEFT
    )

    search_results_frame = tk.Frame(
        right_frame
    )

    search_results_frame.pack(
        fill=tk.BOTH,
        expand=True
    )

    search_results = tk.Text(
        search_results_frame,
        font=("Arial", 10),
        wrap=tk.WORD
    )

    search_results.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=True
    )

    search_results_scrollbar = tk.Scrollbar(
        search_results_frame,
        orient=tk.VERTICAL,
        command=search_results.yview
    )

    search_results_scrollbar.pack(
        side=tk.RIGHT,
        fill=tk.Y
    )

    search_results.config(
        yscrollcommand=search_results_scrollbar.set
    )

    # --------------------------------------------------
    # Message Viewer
    # --------------------------------------------------

    viewer_frame = tk.LabelFrame(
        right_frame,
        text="Conversation Messages",
        font=("Arial", 13, "bold"),
        padx=10,
        pady=10
    )

    viewer_frame.pack(
        fill=tk.BOTH,
        expand=True,
        pady=(15, 0)
    )

    message_viewer = tk.Text(
        viewer_frame,
        font=("Arial", 10),
        wrap=tk.WORD,
        state=tk.DISABLED
    )

    message_viewer.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=True
    )

    message_viewer_scrollbar = tk.Scrollbar(
        viewer_frame,
        orient=tk.VERTICAL,
        command=message_viewer.yview
    )

    message_viewer_scrollbar.pack(
        side=tk.RIGHT,
        fill=tk.Y
    )

    message_viewer.config(
        yscrollcommand=message_viewer_scrollbar.set
    )

    # Message formatting
    message_viewer.tag_configure(
        "left_sender",
        justify="left",
        font=("Arial", 9, "bold"),
        spacing1=8
    )

    message_viewer.tag_configure(
        "left_message",
        justify="left",
        lmargin1=20,
        lmargin2=20,
        rmargin=300,
        spacing1=6,
        spacing3=4,
        background="#F0F0F0"
    )


    message_viewer.tag_configure(
        "right_sender",
        justify="right",
        font=("Arial", 9, "bold"),
        spacing1=8
    )

    message_viewer.tag_configure(
        "right_message",
        justify="right",
        lmargin1=300,
        lmargin2=20,
        rmargin=20,
        spacing1=6,
        spacing3=4,
        background="#DDEBFF"
    )

    message_viewer.tag_configure(
        "left_timestamp",
        justify="left",
        font=("Arial", 8)
    )

    message_viewer.tag_configure(
        "right_timestamp",
        justify="right",
        font=("Arial", 8)
    )

    # --------------------------------------------------
    # Application state
    # --------------------------------------------------

    instagram = None

    # --------------------------------------------------
    # Load Instagram export
    # --------------------------------------------------

    def load_export():

        nonlocal instagram

        folder = filedialog.askdirectory(
            title="Select Instagram Export Folder"
        )

        if not folder:
            return

        try:

            instagram = parser.load_export(
                folder
            )

        except Exception as error:

            selected_label.config(
                text="Could not load Instagram export."
            )

            print(
                "Error loading export:",
                error
            )

            return

        selected_label.config(
            text="Instagram export loaded"
        )

        listbox.delete(
            0,
            tk.END
        )

        for conversation in instagram.conversations:

            listbox.insert(
                tk.END,
                f"{conversation.title} "
                f"({len(conversation.messages)} messages)"
            )

        selected_title.config(
            text="No conversation selected"
        )

        statistics_label.config(
            text="Select a conversation to view statistics."
        )

        search_results.delete(
            "1.0",
            tk.END
        )

        message_viewer.config(
            state=tk.NORMAL
        )

        message_viewer.delete(
            "1.0",
            tk.END
        )

        message_viewer.config(
            state=tk.DISABLED
        )

    # --------------------------------------------------
    # Conversation selection
    # --------------------------------------------------

    def on_conversation_selected(event):

        if instagram is None:
            return

        selection = listbox.curselection()

        if not selection:
            return

        index = selection[0]

        conversation = (
            instagram.conversations[index]
        )

        display_messages(conversation)

        sessions = analyzer.detect_sessions(
            conversation
        )

        average_messages = (
            analyzer.average_session_length(
                conversation
            )
        )

        total_messages = statistics_engine.total_messages(
            conversation
        )

        messages_per_sender = (
            statistics_engine.messages_per_sender(
                conversation
            )
        )

        duration = (
            statistics_engine.conversation_duration(
                conversation
            )
        )

        messages_per_day = (
            statistics_engine.average_messages_per_day(
                conversation
            )
        )

        words_per_message = (
            statistics_engine.average_words_per_message(
                conversation
            )

        )

        messages_by_type = (
            statistics_engine.messages_by_type(
                conversation
            )
        )

        shares_by_platform = (
            statistics_engine.shares_by_platform(
                conversation
            )
        )

        reactions_by_emoji = (
            statistics_engine.reactions_by_emoji(
                conversation
            )
        )

        selected_title.config(
            text=conversation.title
        )

        statistics_label.config(
            text=(
                f"Total Messages: {total_messages:,}\n"
                f"Total Sessions: {len(sessions):,}\n"
                f"Conversation Duration: {duration}\n"
                f"Average Messages / Session: "
                f"{average_messages:.2f}\n"
                f"Average Messages / Day: "
                f"{messages_per_day:.2f}\n"
                f"Average Words / Message: "
                f"{words_per_message:.2f}\n\n"

                f"Messages by Sender:\n"
                + "\n".join(
                    f"  {sender}: {count:,}"
                    for sender, count
                    in messages_per_sender.items()
                )

                + "\n\nMessages by Type:\n"
                + "\n".join(
                    f"  {message_type}: {count:,}"
                    for message_type, count
                    in messages_by_type.items()
                )

                + "\n\nShared Platforms:\n"
                + (
                    "\n".join(
                        f"  {platform}: {count:,}"
                        for platform, count
                        in shares_by_platform.items()
                    )
                    if shares_by_platform
                    else "  None"
                )

                + "\n\nReactions:\n"
                + (
                    "\n".join(
                        f"  {emoji}: {count:,}"
                        for emoji, count
                        in reactions_by_emoji.items()
                    )
                    if reactions_by_emoji
                    else "  None"
                )
            )
        )

        search_results.delete(
            "1.0",
            tk.END
        )

    # --------------------------------------------------
    # Display conversation messages
    # --------------------------------------------------

    def display_messages(conversation):

        message_viewer.config(
            state=tk.NORMAL
        )

        message_viewer.delete(
            "1.0",
            tk.END
        )

        first_participant = (
            conversation.participants[0]
            if conversation.participants
            else None
        )

        for message in conversation.messages:

            is_left = (
                message.sender
                == first_participant
            )

            if is_left:

                sender_tag = "left_sender"
                message_tag = "left_message"

            else:

                sender_tag = "right_sender"
                message_tag = "right_message"

            message_viewer.insert(
                tk.END,
                f"{message.sender}\n",
                sender_tag
            )

            if message.text:

                message_viewer.insert(
                    tk.END,
                    f"{message.text}\n",
                    message_tag
                )

            elif message.share:

                message_viewer.insert(
                    tk.END,
                    f"[{message.share.platform}]\n",
                    message_tag
                )

                if message.share.title:

                    message_viewer.insert(
                        tk.END,
                        f"Title: {message.share.title}\n",
                        message_tag
                    )

                if message.share.creator:

                    message_viewer.insert(
                        tk.END,
                        f"Creator: {message.share.creator}\n",
                        message_tag
                    )

                if message.share.url:

                    message_viewer.insert(
                        tk.END,
                        f"URL: {message.share.url}\n",
                        message_tag
                    )

            elif message.media:

                message_viewer.insert(
                    tk.END,
                    f"[{message.message_type.value}]\n",
                    message_tag
                )

            # Display reactions belonging to this message

            for reaction in message.reactions:

                message_viewer.insert(
                    tk.END,
                    f"{reaction.emoji} "
                    f"{reaction.actor} reacted\n",
                    message_tag
                )

            if is_left:

                timestamp_tag = "left_timestamp"

            else:

                timestamp_tag = "right_timestamp"

            message_viewer.insert(
                tk.END,
                f"{message.timestamp}\n\n",
                timestamp_tag
            )

        message_viewer.config(
            state=tk.DISABLED
        )

    # --------------------------------------------------
    # Display search results
    # --------------------------------------------------

    def display_results(results):

        search_results.delete(
            "1.0",
            tk.END
        )

        if not results:

            search_results.insert(
                tk.END,
                "No results found."
            )

            return

        search_results.insert(
            tk.END,
            f"Found {len(results)} result(s).\n\n"
        )

        for number, message in enumerate(
            results,
            start=1
        ):

            search_results.insert(
                tk.END,
                f"{number}. {message.sender}\n"
            )

            search_results.insert(
                tk.END,
                f"Time: {message.timestamp}\n"
            )

            if message.text:

                search_results.insert(
                    tk.END,
                    f"Text: {message.text}\n"
                )

            if message.share:

                search_results.insert(
                    tk.END,
                    f"Platform: "
                    f"{message.share.platform}\n"
                )

                search_results.insert(
                    tk.END,
                    f"URL: "
                    f"{message.share.url}\n"
                )

                if message.share.creator:

                    search_results.insert(
                        tk.END,
                        f"Creator: "
                        f"{message.share.creator}\n"
                    )

                if message.share.title:

                    search_results.insert(
                        tk.END,
                        f"Title: "
                        f"{message.share.title}\n"
                    )

            search_results.insert(
                tk.END,
                "\n"
            )

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    def perform_search():

        if instagram is None:

            search_results.delete(
                "1.0",
                tk.END
            )

            search_results.insert(
                tk.END,
                "Please select an Instagram export first."
            )

            return

        selection = listbox.curselection()

        if not selection:

            search_results.delete(
                "1.0",
                tk.END
            )

            search_results.insert(
                tk.END,
                "Please select a conversation first."
            )

            return

        index = selection[0]

        conversation = (
            instagram.conversations[index]
        )

        selected_search_type = (
            search_type.get()
        )

        # ----------------------------------------------
        # Search Text
        # ----------------------------------------------

        if selected_search_type == "Search Text":

            keyword = search_entry.get().strip()

            if not keyword:

                search_results.delete(
                    "1.0",
                    tk.END
                )

                search_results.insert(
                    tk.END,
                    "Please enter text to search for."
                )

                return

            query = SearchQuery(
                keyword=keyword
            )

        # ----------------------------------------------
        # Search Spotify
        # ----------------------------------------------

        elif selected_search_type == "Search Spotify Links":

            keyword = search_entry.get().strip()

            if not keyword:

                search_results.delete(
                    "1.0",
                    tk.END
                )

                search_results.insert(
                    tk.END,
                    "Please enter a song title or artist name."
                )

                return

            query = SearchQuery(
                keyword=keyword,
                platform="Spotify"
            )

        # ----------------------------------------------
        # Temporary placeholders
        # ----------------------------------------------

        elif selected_search_type == "Search Shared Links":

            platform = shared_platform.get()

            if not platform:

                search_results.delete(
                    "1.0",
                    tk.END
                )

                search_results.insert(
                    tk.END,
                    "Please select a platform to search."
                )

                return

            query = SearchQuery(
                platform=platform
            )

        elif selected_search_type == "Search by Sender":

            sender = search_entry.get().strip()

            if not sender:

                search_results.delete(
                    "1.0",
                    tk.END
                )

                search_results.insert(
                    tk.END,
                    "Please enter a sender name to search for."
                )

                return

            query = SearchQuery(
                sender=sender
            )

        results = search_engine.search(
            conversation,
            query
        )

        display_results(results)

    # --------------------------------------------------
    # Bindings
    # --------------------------------------------------

    def update_search_controls(event=None):

        if search_type.get() == "Search Shared Links":

            shared_platform.pack(
                side=tk.LEFT,
                padx=(0, 10),
                before=search_entry
            )

        else:

            shared_platform.pack_forget()

    select_button.config(
        command=load_export
    )

    listbox.bind(
        "<<ListboxSelect>>",
        on_conversation_selected
    )

    search_button.config(
        command=perform_search
    )

    search_type.bind(
        "<<ComboboxSelected>>",
        update_search_controls
    )

    root.mainloop()


if __name__ == "__main__":
    main()