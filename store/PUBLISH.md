# Publishing to the Chrome Web Store

Build the package first, from the repo root. It also checks what is inside and runs one benchmark from it.

```sh
npm run package && node scripts/check-package.mjs
```

1. Register at the [Developer Dashboard](https://chrome.google.com/webstore/devconsole). There is a one-time fee. The account's email address cannot be changed later.
2. Click "Add new item" and upload `store/bigoh-meter-<version>.zip`.
3. Fill in the tabs:

| Tab | What goes in |
|---|---|
| Store listing | Text from `description.md`, `screenshot-1.png` to `screenshot-4.png`, and `promo-440x280.png` as the small promo tile |
| Privacy | Single purpose and the reason for each permission from `permissions.md`. Remote code: no. The privacy policy needs a public link, such as `store/privacy-policy.md` on GitHub |
| Distribution | Free, public, all regions |
| Test instructions | The text below |

4. Click "Submit for Review". Untick automatic publishing to choose the moment yourself.

**Test instructions:** Sign in to leetcode.com with any free account. Open https://leetcode.com/problems/two-sum/ in a new tab, choose Python3, and submit the code below. The panel opens at the bottom right and shows a result a few seconds after "Accepted".

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, x in enumerate(nums):
            if target - x in seen:
                return [seen[target - x], i]
            seen[x] = i
```

For an update, raise the version in `extension/package.json`, build the package again, and upload it to the same item.
