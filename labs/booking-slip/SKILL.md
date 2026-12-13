---
name: booking-slip
description: Compare two fictional booking slips on screen and in print simulation. Report exactly which room name remains visible after a change.
---

# Which slip would get you to the right door?

Use the user's language. Open only the local [English exercise](../../docs/booking/index.html)
or [exercício em português](../../docs/booking/index.pt.html) in an available
offline browser. Keep the repository layout. Do not install tools, send data,
submit bookings or print to a device. If you cannot render the page, give
the manual steps below and mark the result **not run**. Reading the HTML
does not establish what is visible.

1. Imagine the reader has no internet. Before opening the explanation, write
   the requirement: the slip must identify the selected room by its exact name.
2. Select A. With print simulation and room change off, record the visible room
   name in the slip. Turn on print simulation and record it again. Use “absent”
   if the name disappears. Do not count hidden text, the floor or the booking ID.
3. Turn simulation off, change rooms, and repeat the screen and simulation
   observations. Undo the room change and verify the initial name returns on
   screen. Repeat the whole sequence with B, starting from both boxes off.
4. Return four Markdown rows: version, room selection (initial or changed),
   screen text, simulated print text, and whether the exact name was preserved.
   Flag a stale name even if the word “Room” or “Sala” remains. If controls
   fail, the screen does not change rooms or the two versions cannot be
   distinguished in simulation, report the comparison as **inconclusive**.
5. Compare your observations with the page explanation. Recommend a version
   only for this requirement. Separate simulated output from actual print
   preview. Neither proves that the reservation was saved.

**Sem agente:** compare as versões A e B na tela e em “Simular impressão”,
antes e depois de “Trocar de sala”. Anote o nome exato ou a ausência dele.
Desfaça a troca e confira se o nome inicial volta. Só então abra a resposta.
