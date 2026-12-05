// ESLint flat config: correctness rules for the site scripts (browser, ES2017, classic scripts).
const js = require("@eslint/js");
const globals = require("globals");

module.exports = [
  { ignores: ["dist/**", "node_modules/**", "prototype/**", "src/js/vendor/**", "docs/**", ".cache/**"] },
  js.configs.recommended,
  {
    files: ["src/js/**/*.js"],
    languageOptions: { ecmaVersion: 2017, sourceType: "script", globals: { ...globals.browser } },
    rules: {
      "no-unused-vars": ["error", { args: "none", caughtErrors: "none" }],
      "no-empty": ["error", { allowEmptyCatch: true }],
      "no-implicit-globals": "error",
      "no-eval": "error",
      "no-implied-eval": "error",
      "no-new-func": "error",
      "eqeqeq": ["error", "smart"],
      "no-restricted-properties": ["error",
        { property: "innerHTML", message: "Use textContent or DOM methods (AGENTS.md rule 3)." },
        { property: "outerHTML", message: "Use textContent or DOM methods (AGENTS.md rule 3)." },
        { property: "insertAdjacentHTML", message: "Use DOM methods (AGENTS.md rule 3)." }]
    }
  },
  {
    files: ["src/js/form-validate.js"],
    languageOptions: { globals: { module: "readonly" } }
  },
  {
    files: ["tests/**/*.js", "tools/**/*.js", "eslint.config.js"],
    languageOptions: { ecmaVersion: 2022, sourceType: "commonjs", globals: { ...globals.node } }
  }
];
