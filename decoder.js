/* HVAC serial number date decoder for acrepairnearme.com.
   Formats (residential, most common styles):
   - Carrier / Bryant / Payne / Day & Night: WWYY + plant letter + sequence (e.g. 3216E54321)
   - Trane / American Standard: 2010+ YYWW + 6 chars (10 chars); 2002-2009 Y + WW + 6 chars (9 chars, starts with digit)
   - Goodman / Amana / Janitrol: YYMM + sequence (all digits)
   - Lennox: plant(2) + YY + month letter (A-M, no I) + sequence (e.g. 5893A12930)
   Works in the browser (window.decodeSerial) and in Node for tests. */
(function (root) {
  var NOW = 2026;
  var MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"];
  var LENNOX_M = "ABCDEFGHJKLM"; // I is skipped

  function yy(two, earliest) {
    // two-digit year -> full year. Years after NOW are treated as 1900s, but not before `earliest`.
    var n = parseInt(two, 10), y = n <= NOW % 100 ? 2000 + n : 1900 + n;
    return y >= earliest ? y : null;
  }
  function weekToMonth(year, week) {
    var d = new Date(Date.UTC(year, 0, 1 + (week - 1) * 7));
    return MONTHS[d.getUTCMonth()];
  }
  function ok(r) { r.ok = true; r.age = NOW - r.year; return r; }
  function fail(msg) { return { ok: false, message: msg }; }

  var BRANDS = {
    carrier: function (s) {
      var m = /^(\d{2})(\d{2})[A-Z]\d{5}$/.exec(s) || /^(\d{2})(\d{2})\d{5,6}$/.exec(s);
      if (!m) return fail("Carrier-family serial numbers made since the 1980s are usually 10 characters: four digits, a letter, then five digits (like 3216E54321).");
      var wk = +m[1], y = yy(m[2], 1980);
      if (wk < 1 || wk > 53 || !y) return fail("The first four digits don't look like a week and year. This may be an older Carrier format from before the 1980s.");
      return ok({ year: y, week: wk, month: weekToMonth(y, wk), how: "Digits 1-2 (" + m[1] + ") are the week and digits 3-4 (" + m[2] + ") are the year." });
    },
    trane: function (s) {
      var m = /^(\d{2})(\d{2})[A-Z0-9]{6}$/.exec(s);
      if (m) {
        var y = yy(m[1], 2010), wk = +m[2];
        if (y && wk >= 1 && wk <= 53) return ok({ year: y, week: wk, month: weekToMonth(y, wk), how: "Since 2010, digits 1-2 (" + m[1] + ") are the year and digits 3-4 (" + m[2] + ") are the week." });
      }
      m = /^([2-9])(\d{2})[A-Z0-9]{6}$/.exec(s);
      if (m) {
        var y2 = 2000 + +m[1], wk2 = +m[2];
        if (wk2 >= 1 && wk2 <= 53) return ok({ year: y2, week: wk2, month: weekToMonth(y2, wk2), how: "From 2002 to 2009, digit 1 (" + m[1] + ") is the year and digits 2-3 (" + m[2] + ") are the week." });
      }
      if (/^[A-Z]\d{2}/.test(s)) return fail("Serial numbers that start with a letter were used on Trane and American Standard units built before 2002. If yours is one, the unit is more than 24 years old.");
      return fail("Trane and American Standard serials are usually 10 characters starting with four digits (2010 and later) or 9 characters starting with one digit (2002 to 2009).");
    },
    goodman: function (s) {
      var m = /^(\d{2})(\d{2})\d{5,6}$/.exec(s);
      if (!m) return fail("Goodman, Amana and Janitrol serial numbers are usually 10 digits with no letters (like 1609123456).");
      var y = yy(m[1], 1990), mo = +m[2];
      if (!y || mo < 1 || mo > 12) return fail("The first four digits don't match the usual year and month pattern. Check the label for a separate manufacture date.");
      return ok({ year: y, month: MONTHS[mo - 1], how: "Digits 1-2 (" + m[1] + ") are the year and digits 3-4 (" + m[2] + ") are the month." });
    },
    lennox: function (s) {
      var m = /^(\d{2})(\d{2})([A-HJ-M])\d{4,5}$/.exec(s);
      if (!m) return fail("Lennox serial numbers are usually 10 characters: four digits, a letter, then five digits (like 5893A12930).");
      var y = yy(m[2], 1973);
      if (!y) return fail("Digits 3-4 don't look like a valid year.");
      return ok({ year: y, month: MONTHS[LENNOX_M.indexOf(m[3])], how: "Digits 1-2 (" + m[1] + ") are the plant code, digits 3-4 (" + m[2] + ") are the year, and the letter " + m[3] + " is the month." });
    }
  };
  BRANDS.bryant = BRANDS.payne = BRANDS.carrier;
  BRANDS["american-standard"] = BRANDS.trane;
  BRANDS.amana = BRANDS.janitrol = BRANDS.goodman;

  function decodeSerial(brand, serial) {
    var s = String(serial || "").toUpperCase().replace(/[\s\-]/g, "");
    if (!s) return fail("Enter the serial number from the unit's label.");
    var f = BRANDS[brand];
    if (!f) return fail("Choose a brand.");
    return f(s);
  }
  root.decodeSerial = decodeSerial;
  if (typeof module !== "undefined") module.exports = decodeSerial;
})(typeof window !== "undefined" ? window : this);
