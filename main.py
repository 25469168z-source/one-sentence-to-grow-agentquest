# One Sentence to Grow AgentQuest - daily check-in streak badge idea
import os
sentence = "Add a daily check-in streak badge that unlocks a rare badge after 7 consecutive check-ins, so missing a day costs the streak and brings users back every day to mint it."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
