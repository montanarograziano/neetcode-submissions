class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        cur_words = []
        cur_letters = 0
        res = []

        for w in words:
            if cur_letters + len(w) + len(cur_words) > maxWidth:
                total_spaces = maxWidth - cur_letters
                gaps = len(cur_words) - 1

                if gaps > 0:
                    base_spaces = total_spaces // gaps
                    extras = total_spaces % gaps
                    line = []
                    for j in range(gaps):
                        spaces_for_gap = base_spaces + (1 if j < extras else 0)
                        line.append(cur_words[j])
                        line.append(" " * spaces_for_gap)
                    line.append(cur_words[-1])
                    res.append("".join(line))
                else:
                    res.append(cur_words[0] + " " * total_spaces)

                # Reset the bucket before adding w to the new line
                cur_words = []
                cur_letters = 0

            cur_words.append(w)
            cur_letters += len(w)

        last_line = " ".join(cur_words)
        res.append(last_line + " " * (maxWidth - len(last_line)))
        return res