/* Contact form rules, shared by the browser (window.AminaForm) and Node unit tests (module.exports). */
(function (root) {
  'use strict';
  var EMAIL_RE = /^[^\s@<>()[\]\\,;:"]+@[^\s@<>()[\]\\,;:"]+\.[A-Za-z]{2,}$/;
  var MIN = 10, MAX = 1000;

  /* values: {name, email, message} (already trimmed); messages: error texts in the page language.
     Returns an object with one entry per invalid field; empty object means valid. */
  function validate(values, messages) {
    var m = messages || {}, out = {};
    if (!values.name) out.name = m.err_required || 'required';
    if (!values.email) out.email = m.err_required || 'required';
    else if (!EMAIL_RE.test(values.email)) out.email = m.err_email || 'email';
    if (!values.message) out.message = m.err_required || 'required';
    else if (values.message.length < MIN) out.message = m.err_short || 'short';
    else if (values.message.length > MAX) out.message = m.err_long || 'long';
    return out;
  }

  /* Builds the mailto: link. Every part is URL-encoded; lines are separated by CRLF (RFC 6068). */
  function mailto(address, subjectPrefix, values) {
    var subject = (subjectPrefix || 'amina.os') + ': ' + values.topic;
    var body = values.message + '\r\n\r\n' + values.name + ' <' + values.email + '>';
    return { body: body, href: 'mailto:' + address + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body) };
  }

  var api = { validate: validate, mailto: mailto, MIN: MIN, MAX: MAX };
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.AminaForm = api;
})(this);
