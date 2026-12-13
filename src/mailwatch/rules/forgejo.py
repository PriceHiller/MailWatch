import dataclasses
from typing import override

from mailwatch.actions.folder import move_message_to_folder
from mailwatch.rules.base import MessageContext, Rule, RuleResult


@dataclasses.dataclass(frozen=True)
class ForgejoRule(Rule):
    ci_folder: str = "Forgejo"

    @override
    def handle(self, context: MessageContext) -> RuleResult:
        if context.message.from_ != "forgejo@pricehiller.com":
            return RuleResult.CONTINUE

        if move_message_to_folder(context, self.ci_folder):
            return RuleResult.STOP

        return RuleResult.CONTINUE
