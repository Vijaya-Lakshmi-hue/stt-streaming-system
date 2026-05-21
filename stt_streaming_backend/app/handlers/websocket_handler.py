import logging

from fastapi import (
    WebSocket,
    WebSocketDisconnect
)

from app.handlers.stream_handler import (
    StreamHandler
)

logger = logging.getLogger(__name__)


async def handle_websocket(
    websocket: WebSocket
):
    """
    Manages websocket audio streaming.
    """

    # Accept websocket connection
    await websocket.accept()

    logger.info(
        "Client connected to WebSocket"
    )

    # Create stream handler
    handler = StreamHandler()

    try:

        while True:

            # Receive binary audio data
            data = await websocket.receive_bytes()

            if not data:

                logger.warning(
                    "Received empty chunk"
                )

                continue

            # Save chunk
            file_path = await handler.save_chunk(
                data
            )

            # Transcribe stream
            text = await handler.transcribe_chunk(
                file_path
            )

            # Send transcript
            response = {
                "chunk_id": handler.chunk_counter,
                "text": text
            }

            await websocket.send_json(
                response
            )

    except WebSocketDisconnect:

        logger.info(
            "Client disconnected normally"
        )

    except Exception as e:

        logger.error(
            f"WebSocket error: {e}"
        )

        try:

            await websocket.send_json({
                "error": str(e)
            })

        except:
            pass

    finally:

        # Cleanup files
        handler.cleanup()

        logger.info(
            f"Session ended. "
            f"Total chunks processed: "
            f"{handler.chunk_counter}"
        )