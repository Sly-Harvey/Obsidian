---
up:
  - "[[03 - Resources/Bases/CALENDAR.base#Daily]]"
related:
created: <% tp.date.now('YYYY-MM-DD HH:mm') %>
tags:
  - journal/daily
aliases:
enjoyment:
---
# <% tp.date.now('YYYY-MM-DD', 0, tp.file.title, "YYYY-MM-DD") %>

### [[04 - Calendar/Daily/<% tp.date.now('YYYY', -1, tp.file.title, "YYYY-MM-DD") %>/<% tp.date.now('MM', -1, tp.file.title, "YYYY-MM-DD") %>/<% tp.date.now('YYYY-MM-DD', -1, tp.file.title, "YYYY-MM-DD") %>|Yesterday]] | [[04 - Calendar/Daily/<% tp.date.now('YYYY', 1, tp.file.title, "YYYY-MM-DD") %>/<% tp.date.now('MM', 1, tp.file.title, "YYYY-MM-DD") %>/<% tp.date.now('YYYY-MM-DD', 1, tp.file.title, "YYYY-MM-DD") %>|Tomorrow]]

### Week Summary: [[04 - Calendar/Weekly/<% tp.date.now('YYYY', 0, tp.file.title, "YYYY-MM-DD") %>/<% moment(tp.file.title).format("gggg-[W]ww") %>|<% moment(tp.file.title).format("gggg-[W]ww") %>]]

> [!note]- Created Notes
> ![[Calendar.base#Notes this day]]

## Notes

<% tp.file.cursor() %>