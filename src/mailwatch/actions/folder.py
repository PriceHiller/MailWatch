import logging
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from mailwatch.rules.base import MessageContext

logger = logging.getLogger(__name__)


def move_message_to_folder(ctx: "MessageContext", folder: str) -> bool:
    """Move a message to a folder, returning False if it has no UID."""
    mailbox = ctx.mailbox
    message = ctx.message

    if not message.uid:
        logger.warning(
            "Message contained no UID, skipping!",
            extra={"context": {"subject": message.subject, "date": message.date}},
        )
        return False

    if not mailbox.folder.exists(folder):
        logger.info(
            "Creating missing folder '%s'",
            folder,
            extra={"context": {"folder": folder}},
        )
        _ = mailbox.folder.create(folder)  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]

        # CREATE does not subscribe a folder; some clients hide unsubscribed folders.
        _ = mailbox.folder.subscribe(folder, True)  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]

    _ = mailbox.move(message.uid, folder)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    logger.info(
        f"Moved message to '{folder}'",
        extra={
            "context": {
                "folder": folder,
                "uid": message.uid,
                "subject": message.subject,
            }
        },
    )
    return True
