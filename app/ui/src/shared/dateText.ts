// How a date and a time of day are written: "28 Sep 2026", "20:27".
// Month names are fixed rather than from toLocaleDateString, which gives
// "Sept" in some browsers; they match the backend's "%b".

// Contents
//
// 1. Dates and times
//    - MONTHS
//    - dateText()
//    - clockTime()

// 1. Dates and times

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

/** "28 Sep 2026", or "28 Sep" without the year. */
export function dateText(when: Date, withYear = true): string {
  const day = `${when.getDate()} ${MONTHS[when.getMonth()]}`;
  return withYear ? `${day} ${when.getFullYear()}` : day;
}

/** "20:27", on a 24-hour clock. */
export function clockTime(when: Date): string {
  return `${String(when.getHours()).padStart(2, "0")}:${String(when.getMinutes()).padStart(2, "0")}`;
}
