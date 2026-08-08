import os
import tkinter as tk
from tkinter import filedialog
from tkinter import ttk

from parsers.instagram import InstagramParser
from analytics.session import SessionAnalyzer
from analytics.statistics import StatisticsEngine
from analytics.insights import InsightsEngine
from models.search_query import SearchQuery
from search.engine import SearchEngine


def main():

    parser = InstagramParser()
    analyzer = SessionAnalyzer()
    statistics_engine = StatisticsEngine()
    insights_engine = InsightsEngine()
    search_engine = SearchEngine()

    root = tk.Tk()

    root.title("Conversation Bubble")
    icon_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "conversation_bubble.ico"
    )

    root.iconbitmap(icon_path)
    root.geometry("1100x700")

    # --------------------------------------------------
    # Title
    # --------------------------------------------------

    title = tk.Label(
        root,
        text="Conversation Bubble",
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

    # --------------------------------------------------
    # Overview card
    # --------------------------------------------------

    overview_frame = tk.LabelFrame(
        statistics_frame,
        text="Overview",
        font=("Arial", 12, "bold"),
        padx=12,
        pady=10
    )

    overview_frame.pack(
        fill=tk.X,
        pady=(0, 10)
    )

    overview_label = tk.Label(
        overview_frame,
        justify="left",
        anchor="w",
        font=("Arial", 10)
    )

    overview_label.pack(
        anchor="w",
        fill=tk.X
    )

    # --------------------------------------------------
    # Participation card
    # --------------------------------------------------

    participation_frame = tk.LabelFrame(
        statistics_frame,
        text="Participation",
        font=("Arial", 12, "bold"),
        padx=12,
        pady=10
    )

    participation_frame.pack(
        fill=tk.X,
        pady=(0, 10)
    )

    participation_label = tk.Text(
        participation_frame,
        height=12,
        font=("Arial", 10),
        wrap=tk.WORD,
        borderwidth=0,
        highlightthickness=0,
        bg=participation_frame.cget("bg")
    )

    participation_label.pack(
        fill=tk.X
    )

    participation_label.tag_configure(
        "participant_name",
        font=("Arial", 11, "bold")
    )


    # --------------------------------------------------
    # Session activity card
    # --------------------------------------------------

    session_frame = tk.LabelFrame(
        statistics_frame,
        text="Session Activity",
        font=("Arial", 12, "bold"),
        padx=12,
        pady=10
    )

    session_frame.pack(
        fill=tk.X,
        pady=(0, 10)
    )

    session_label = tk.Text(
        session_frame,
        height=12,
        font=("Arial", 10),
        wrap=tk.WORD,
        borderwidth=0,
        highlightthickness=0,
        bg=session_frame.cget("bg")
    )

    session_label.pack(
        fill=tk.X
    )

    session_label.tag_configure(
        "session_heading",
        font=("Arial", 10, "bold")
    )

    # --------------------------------------------------
    # Content card
    # --------------------------------------------------

    content_frame = tk.LabelFrame(
        statistics_frame,
        text="Content",
        font=("Arial", 12, "bold"),
        padx=12,
        pady=10
    )

    content_frame.pack(
        fill=tk.X,
        pady=(0, 10)
    )

    content_label = tk.Text(
        content_frame,
        height=8,
        font=("Arial", 10),
        wrap=tk.WORD,
        borderwidth=0,
        highlightthickness=0,
        bg=content_frame.cget("bg")
    )

    content_label.pack(
        fill=tk.X
    )

    content_label.tag_configure(
        "content_heading",
        font=("Arial", 10, "bold")
    )

    # --------------------------------------------------
    # Reactions card
    # --------------------------------------------------

    reaction_frame = tk.LabelFrame(
        statistics_frame,
        text="Reactions",
        font=("Arial", 12, "bold"),
        padx=12,
        pady=10
    )

    reaction_frame.pack(
        fill=tk.X,
        pady=(0, 10)
    )

    reaction_label = tk.Text(
        reaction_frame,
        height=6,
        font=("Arial", 10),
        wrap=tk.WORD,
        borderwidth=0,
        highlightthickness=0,
        bg=reaction_frame.cget("bg")
    )

    reaction_label.pack(
        fill=tk.X
    )

    reaction_label.tag_configure(
        "reaction_heading",
        font=("Arial", 10, "bold")
    )

    # --------------------------------------------------
    # Insights card
    # --------------------------------------------------

    insight_frame = tk.LabelFrame(
        statistics_frame,
        text="Insights",
        font=("Arial", 12, "bold"),
        padx=12,
        pady=10
    )

    insight_frame.pack(
        fill=tk.X
    )

    insight_label = tk.Text(
        insight_frame,
        height=8,
        font=("Arial", 10),
        wrap=tk.WORD,
        borderwidth=0,
        highlightthickness=0,
        bg=insight_frame.cget("bg")
    )

    insight_label.pack(
        fill=tk.X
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

        overview_label.config(
            text="Select a conversation to view statistics."
        )

        #=============================================

        participation_label.config(
            state=tk.NORMAL
        )

        participation_label.delete(
            "1.0",
            tk.END
        )

        participation_label.config(
            state=tk.DISABLED
        )

        #=============================================

        session_label.config(
            state=tk.NORMAL
        )

        session_label.delete(
            "1.0",
            tk.END
        )

        session_label.config(
            state=tk.DISABLED
        )

        #=============================================

        content_label.config(
            state=tk.NORMAL
        )

        content_label.delete(
            "1.0",
            tk.END
        )

        content_label.config(
            state=tk.DISABLED
        )

        #=============================================

        reaction_label.config(
            state=tk.NORMAL
        )

        reaction_label.delete(
            "1.0",
            tk.END
        )

        reaction_label.config(
            state=tk.DISABLED
        )

        #=============================================

        insight_label.config(
            state=tk.NORMAL
        )

        insight_label.delete(
            "1.0",
            tk.END
        )

        insight_label.config(
            state=tk.DISABLED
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

        message_percentages = (
            statistics_engine.message_percentage_per_sender(
                conversation
            )
        )

        text_messages_per_sender = (
            statistics_engine.text_messages_per_sender(
                conversation
            )
        )

        average_words_per_sender = (
            statistics_engine.average_words_per_sender(
                conversation
            )
        )

        shares_per_sender = (
            statistics_engine.shares_per_sender(
                conversation
            )
        )

        media_per_sender = (
            statistics_engine.media_per_sender(
                conversation
            )
        )

        reactions_received_per_sender = (
            statistics_engine.reactions_received_per_sender(
                conversation
            )
        )

        average_session_duration = (
            analyzer.average_session_duration(
                conversation
            )
        )

        sessions_started = (
            analyzer.session_starts_per_participant(
                conversation
            )
        )

        sessions_finished = (
            analyzer.session_finishes_per_participant(
                conversation
            )
        )

        average_session_balance = (
            analyzer.average_session_message_balance(
                conversation
            )
        )

        messages_per_minute = (
            analyzer.average_messages_per_minute(
                conversation
            )
        )

        messages_per_hour = (
            analyzer.average_messages_per_hour(
                conversation
            )
        )

        insights = (
            insights_engine.generate_insights(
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

        overview_text = (
            f"Total Messages: {total_messages:,}\n"
            f"Total Sessions: {len(sessions):,}\n"
            f"Conversation Duration: {duration}\n"
            f"Average Messages / Day: {messages_per_day:.2f}\n"
            f"Average Messages / Session: {average_messages:.2f}\n"
            f"Average Session Duration: {average_session_duration}"
        )

        overview_label.config(
            text=overview_text
        )


        participation_label.config(
            state=tk.NORMAL
        )

        participation_label.delete(
            "1.0",
            tk.END
        )

        for sender in messages_per_sender:

            participation_label.insert(
                tk.END,
                f"{sender}\n",
                "participant_name"
            )

            participation_label.insert(
                tk.END,
                f"  Messages: "
                f"{messages_per_sender.get(sender, 0):,} "
                f"({message_percentages.get(sender, 0):.2f}%)\n"
            )

            participation_label.insert(
                tk.END,
                f"  Text Messages: "
                f"{text_messages_per_sender.get(sender, 0):,}\n"
            )

            participation_label.insert(
                tk.END,
                f"  Average Words / Text Message: "
                f"{average_words_per_sender.get(sender, 0):.2f}\n"
            )

            participation_label.insert(
                tk.END,
                f"  Shares: "
                f"{shares_per_sender.get(sender, 0):,}\n"
            )

            participation_label.insert(
                tk.END,
                f"  Media: "
                f"{media_per_sender.get(sender, 0):,}\n"
            )

            participation_label.insert(
                tk.END,
                f"  Reactions Received: "
                f"{reactions_received_per_sender.get(sender, 0):,}\n\n"
            )

        participation_label.config(
            state=tk.DISABLED
        )

        session_label.config(
            state=tk.NORMAL
        )

        session_label.delete(
            "1.0",
            tk.END
        )

        session_label.insert(
            tk.END,
            "Average Messages / Minute: "
            f"{messages_per_minute:.2f}\n"
        )

        session_label.insert(
            tk.END,
            "Average Messages / Hour: "
            f"{messages_per_hour:.2f}\n\n"
        )

        session_label.insert(
            tk.END,
            "Sessions Started\n",
            "session_heading"
        )

        if sessions_started:

            for sender, count in sessions_started.items():

                session_label.insert(
                    tk.END,
                    f"  {sender}: {count:,}\n"
                )

        else:

            session_label.insert(
                tk.END,
                "  None\n"
            )

        session_label.insert(
            tk.END,
            "\nSessions Finished\n",
            "session_heading"
        )

        if sessions_finished:

            for sender, count in sessions_finished.items():

                session_label.insert(
                    tk.END,
                    f"  {sender}: {count:,}\n"
                )

        else:

            session_label.insert(
                tk.END,
                "  None\n"
            )

        session_label.insert(
            tk.END,
            "\nAverage Session Message Balance\n",
            "session_heading"
        )

        if average_session_balance:

            for sender, percentage in average_session_balance.items():

                session_label.insert(
                    tk.END,
                    f"  {sender}: {percentage:.2f}%\n"
                )

        else:

            session_label.insert(
                tk.END,
                "  None\n"
            )

        session_label.config(
            state=tk.DISABLED
        )


        content_label.config(
            state=tk.NORMAL
        )

        content_label.delete(
            "1.0",
            tk.END
        )

        content_label.insert(
            tk.END,
            "Messages by Type\n",
            "content_heading"
        )

        for message_type, count in messages_by_type.items():

            content_label.insert(
                tk.END,
                f"  {message_type}: {count:,}\n"
            )

        content_label.insert(
            tk.END,
            "\nShares by Platform\n",
            "content_heading"
        )

        if shares_by_platform:

            for platform, count in shares_by_platform.items():

                content_label.insert(
                    tk.END,
                    f"  {platform}: {count:,}\n"
                )

        else:

            content_label.insert(
                tk.END,
                "  None\n"
            )

        content_label.config(
            state=tk.DISABLED
        )

        reaction_label.config(
            state=tk.NORMAL
        )

        reaction_label.delete(
            "1.0",
            tk.END
        )

        reaction_label.insert(
            tk.END,
            "Reaction Types\n",
            "reaction_heading"
        )

        if reactions_by_emoji:

            for emoji, count in reactions_by_emoji.items():

                reaction_label.insert(
                    tk.END,
                    f"  {emoji}: {count:,}\n"
                )

        else:

            reaction_label.insert(
                tk.END,
                "  None\n"
            )

        reaction_label.config(
            state=tk.DISABLED
        )

        insight_label.config(
            state=tk.NORMAL
        )

        insight_label.delete(
            "1.0",
            tk.END
        )

        if insights:

            for insight in insights:

                insight_label.insert(
                    tk.END,
                    f"• {insight}\n\n"
                )

        else:

            insight_label.insert(
                tk.END,
                "No additional insights available.\n"
            )

        insight_label.config(
            state=tk.DISABLED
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