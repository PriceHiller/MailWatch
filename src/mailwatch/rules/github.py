import dataclasses
from typing import override

from mailwatch.actions.folder import move_message_to_folder
from mailwatch.rules.base import MessageContext, Rule, RuleResult


@dataclasses.dataclass(frozen=True)
class GithubRule(Rule):
    folder: str = "Github"

    @override
    def handle(self, context: MessageContext) -> RuleResult:
        if not context.message.from_.lower().endswith((".github.com", "@github.com")):
            return RuleResult.CONTINUE

        if move_message_to_folder(context, self.folder):
            return RuleResult.STOP

        return RuleResult.CONTINUE
