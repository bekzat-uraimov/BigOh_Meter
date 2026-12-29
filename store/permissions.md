# Reasons for each permission

**Single purpose:** time a user's accepted LeetCode Python submission against bundled reference solutions, on the user's computer.

**offscreen:** Python runs in a web worker. A Manifest V3 service worker cannot start one, so the extension opens an offscreen document that can.

**storage:** saves three settings: automatic runs, collapsed panel, and debug log.

**Site access to `https://leetcode.com/problems/*`:** the extension reads the page's own submit request and its result, to run the submitted Python code and to know when it was accepted. It then draws the report on the same page. It sends no requests to LeetCode.

**Remote code:** none. The Python interpreter (Pyodide, compiled to WebAssembly) and all reference solutions are in the package. `wasm-unsafe-eval` is needed to start WebAssembly.

**Web accessible resources:** the eight pictures of the cloud, only for leetcode.com. A page can only show an extension's picture this way.
