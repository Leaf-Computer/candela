import unittest

from commit_guidelines import problems

HUMAN = "Jane Doe <jane@example.com>"
LLM = "An LLM proofread the docs and a human accepted the fixes."
GOOD = f"Fix typo\n\nLLM-Use: {LLM}\nSigned-off-by: Jane Doe <jane@example.com>\n"


class ProblemsTest(unittest.TestCase):
    def test_accepts_compliant_messages(self):
        self.assertEqual(problems(GOOD, HUMAN), [])
        self.assertEqual(problems(GOOD.replace(LLM, "No LLM was used."), HUMAN), [])
        # Human co-authors are welcome.
        self.assertEqual(problems(GOOD + "Co-Authored-By: Sam Lee <sam@example.com>\n", HUMAN), [])

    def test_rejects_violations(self):
        cases = {
            # Every commit must say how LLMs were (or were not) used.
            "missing LLM-Use": (GOOD.replace("LLM-Use:", "Note:"), HUMAN),
            # A bare trailer key explains nothing.
            "empty LLM-Use": (GOOD.replace(LLM, ""), HUMAN),
            # Git drops comment lines, so a commented-out trailer never reaches the commit.
            "LLM-Use only in a comment": (GOOD.replace("LLM-Use:", "# LLM-Use:"), HUMAN),
            # The DCO sign-off is required; other trailers don't count.
            "missing sign-off": (GOOD.replace("Signed-off-by:", "Reviewed-by:"), HUMAN),
            # Agents must not be credited as co-authors.
            "AI co-author": (GOOD + "Co-Authored-By: Claude <noreply@anthropic.com>\n", HUMAN),
            # Agent advertising lines (usually prefixed with an emoji) are banned.
            "generated with": ("\U0001F916 Generated with a tool\n\n" + GOOD, HUMAN),
            # Agent session links must not leak into history.
            "session link": (GOOD + "https://claude.ai/code/session_1\n", HUMAN),
            # The commit author must be the responsible human, not an agent.
            "AI author": (GOOD, "Claude <noreply@anthropic.com>"),
            # Likewise, an agent cannot sign off on its own work.
            "AI sign-off": (GOOD.replace("Jane Doe <jane@example.com>", "Claude <noreply@anthropic.com>"), HUMAN),
        }
        for name, (message, author) in cases.items():
            with self.subTest(name):
                self.assertTrue(problems(message, author))


if __name__ == "__main__":
    unittest.main()
