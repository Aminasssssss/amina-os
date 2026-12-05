// Unit tests for the contact form rules (Node built-in test runner): node --test tests/js/
const test = require("node:test");
const assert = require("node:assert/strict");
const F = require("../../src/js/form-validate.js");

const M = { err_required: "R", err_email: "E", err_short: "S", err_long: "L" };
const ok = { name: "Aru", email: "aru@example.com", message: "Hello, about an internship" };

test("valid input has no errors", () => {
  assert.deepEqual(F.validate(ok, M), {});
});

test("empty fields are all required", () => {
  assert.deepEqual(F.validate({ name: "", email: "", message: "" }, M), { name: "R", email: "R", message: "R" });
});

test("email format", () => {
  for (const bad of ["a@b", "a b@c.com", "@c.com", "a@.com", "a@b.c", "<a>@b.com"]) {
    assert.equal(F.validate({ ...ok, email: bad }, M).email, "E", bad);
  }
  for (const good of ["a@b.co", "first.last+tag@uni.edu.kz", "x_y@sub.domain.org"]) {
    assert.equal(F.validate({ ...ok, email: good }, M).email, undefined, good);
  }
});

test("message length boundaries 10 and 1000", () => {
  assert.equal(F.validate({ ...ok, message: "x".repeat(9) }, M).message, "S");
  assert.equal(F.validate({ ...ok, message: "x".repeat(10) }, M).message, undefined);
  assert.equal(F.validate({ ...ok, message: "x".repeat(1000) }, M).message, undefined);
  assert.equal(F.validate({ ...ok, message: "x".repeat(1001) }, M).message, "L");
});

test("HTML-like text is accepted as plain text and encoded in the link", () => {
  const v = { ...ok, name: "<script>alert(1)</script>", message: "<img src=x onerror=alert(1)>", topic: "Hackathon team" };
  assert.deepEqual(F.validate(v, M), {});
  const m = F.mailto("amina@example.com", "From amina.os", v);
  assert.ok(!m.href.includes("<"), "no raw < in the mailto link");
  assert.ok(m.href.startsWith("mailto:amina@example.com?subject=From%20amina.os%3A%20Hackathon%20team&body="));
});

test("mail body uses CRLF line breaks", () => {
  const m = F.mailto("a@b.co", "P", { ...ok, topic: "T" });
  assert.ok(m.body.includes("\r\n\r\nAru <aru@example.com>"));
  assert.ok(m.href.includes("%0D%0A%0D%0A"));
});
