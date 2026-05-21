import os
import logging
import subprocess

from app.ai.whisper_engine import transcribe_audio

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class StreamHandler:
    """
    Handles audio streaming and transcription.
    """

    def __init__(self, chunk_dir="audio_chunks"):

        self.chunk_dir = chunk_dir
        self.chunk_counter = 0

        # Store previous transcript
        self.previous_transcript = ""

        # Single continuous stream file
        self.stream_file = os.path.join(
            self.chunk_dir,
            "live_stream.webm"
        )

        # WAV file
        self.wav_file = os.path.join(
            self.chunk_dir,
            "live_stream.wav"
        )

        # Ensure directory exists
        if not os.path.exists(self.chunk_dir):
            os.makedirs(self.chunk_dir)

        # Clear previous files
        if os.path.exists(self.stream_file):
            os.remove(self.stream_file)

        if os.path.exists(self.wav_file):
            os.remove(self.wav_file)

    async def save_chunk(self, audio_data: bytes) -> str:
        """
        Appends incoming audio chunks
        into one continuous WebM file.
        """

        self.chunk_counter += 1

        try:

            # First chunk creates file
            # Remaining chunks append
            mode = (
                "wb"
                if self.chunk_counter == 1
                else "ab"
            )

            with open(self.stream_file, mode) as f:
                f.write(audio_data)

            logger.info(
                f"Appended chunk {self.chunk_counter}"
            )

            return self.stream_file

        except Exception as e:

            logger.error(f"Error saving chunk: {e}")
            raise

    async def transcribe_chunk(self, file_path: str) -> str:
        """
        Convert WebM -> WAV and transcribe.
        Returns only NEW transcript text.
        """

        try:

            logger.info(
                f"Starting transcription for: {file_path}"
            )

            # Remove old wav before conversion
            if os.path.exists(self.wav_file):
                os.remove(self.wav_file)

            command = [
                "ffmpeg",
                "-y",
                "-i",
                file_path,
                self.wav_file
            ]

            result = subprocess.run(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )

            # Check WAV creation
            if not os.path.exists(self.wav_file):

                logger.error(
                    f"FFmpeg conversion failed:\n"
                    f"{result.stderr.decode()}"
                )

                return "Audio conversion failed"

            # Whisper transcription
            transcript = transcribe_audio(
                self.wav_file
            ).strip()

            # Extract only NEW text
            new_text = transcript.replace(
                self.previous_transcript,
                ""
            ).strip()

            # Update stored transcript
            self.previous_transcript = transcript

            logger.info(
                f"New transcript: {new_text}"
            )

            return new_text if new_text else ""

        except Exception as e:

            logger.error(
                f"Transcription error: {e}"
            )

            return "Transcription failed"

    def cleanup(self):
        """
        Cleanup generated files.
        """

        try:

            if os.path.exists(self.stream_file):
                os.remove(self.stream_file)

                logger.info(
                    f"Deleted: {self.stream_file}"
                )

            if os.path.exists(self.wav_file):
                os.remove(self.wav_file)

                logger.info(
                    f"Deleted: {self.wav_file}"
                )

        except Exception as e:

            logger.error(
                f"Cleanup error: {e}"
            )