from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")
import streamlit as st

st.set_page_config(page_title="AI YouTube Assistant")

st.title("🎥 AI YouTube Research Assistant")

query = st.text_input("Enter topic")

# ---------------- SAFE SEARCH BUTTON ----------------
if st.button("Search") and query:

    st.write("🔍 Searching for:", query)

    try:
        # Import inside try (prevents crash)
        from googleapiclient.discovery import build
        from youtube_transcript_api import YouTubeTranscriptApi
        from sentence_transformers import SentenceTransformer, util

        # API KEY (PUT YOUR REAL KEY HERE)
        API_KEY = "YOUTUBE_API_KEY"

        # Load model safely
        st.write("⚙ Loading AI model...")
        model = SentenceTransformer('all-MiniLM-L6-v2')

        # YouTube API
        youtube = build("youtube", "v3", developerKey=API_KEY)

        request = youtube.search().list(
            q=query,
            part="snippet",
            type="video",
            maxResults=3
        )

        response = request.execute()

        st.success("✅ Videos fetched successfully")

        # ---------------- PROCESS VIDEOS ----------------
        for item in response["items"]:
            title = item["snippet"]["title"]
            video_id = item["id"]["videoId"]

            st.subheader(title)
            st.write(f"https://www.youtube.com/watch?v={video_id}")

            # ----------- TRANSCRIPT -----------
            try:
                transcript = YouTubeTranscriptApi.get_transcript(video_id)

                texts = [t['text'] for t in transcript]
                times = [t['start'] for t in transcript]

                if texts:
                    st.write("⏱ Relevant Parts:")

                    text_embeddings = model.encode(texts, convert_to_tensor=True)
                    query_embedding = model.encode(query, convert_to_tensor=True)

                    scores = util.cos_sim(query_embedding, text_embeddings)[0]
                    top_results = scores.topk(3)

                    for idx in top_results.indices:
                        st.write(
                            f"👉 {texts[idx]} (at {round(times[idx])} sec)"
                        )

                    # ----------- NOTES -----------
                    st.write("📘 Notes:")
                    full_text = " ".join(texts)
                    st.write(full_text[:400] + "...")

                    # ----------- QUESTIONS -----------
                    st.write("❓ Questions:")
                    st.write("- What is the main idea?")
                    st.write("- What are key concepts?")
                    st.write("- How can this be applied?")

                else:
                    st.warning("No transcript text found")

            except Exception as e:
                st.warning("Transcript not available")

    except Exception as e:
        st.error(f"❌ Error: {e}")

# ---------------- EMPTY STATE ----------------
elif query == "":
    st.info("👆 Enter a topic and click Search")