def proverb(*words, qualifier = None):
    ans = []
    if words:
        for i in range(len(words)-1):
            ans.append(f"For want of a {words[i]} the {words[i+1]} was lost.")
        if qualifier:
            ans.append(f"And all for the want of a {qualifier} {words[0]}.")
        else:
            ans.append(f"And all for the want of a {words[0]}.")
    return ans
