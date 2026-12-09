# One Sentence to Grow AgentQuest - daily check-in streak badge idea
import os

SENTENCE = "Add a daily check-in streak badge that unlocks a rare badge after 7 consecutive check-ins, so missing a day costs the streak and brings users back every day to mint it."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()

# Streak lost on a missed day keeps users coming back daily
