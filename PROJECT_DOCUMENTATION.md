# Champions Auction — Project Documentation

## 1. Project identity

- Product: Champions Auction
- Live URL: https://playfootballauction.vercel.app/
- Source repository: https://github.com/abulbashar27022007-ctrl/champions-auction
- Hosting: Vercel
- Backend service: Firebase Realtime Database
- Firebase project ID: `play-auction`

## 2. Architecture overview

The project is primarily a browser application. The main page and much of the application logic are contained in `index.html`. Static game datasets are stored as JSON files in the repository root. Firebase configuration is kept in `firebase-config.js`.

Online multiplayer uses Firebase Realtime Database to synchronize room state. The current implementation stores serialized game state at:

```
rooms/<ROOM_CODE>/state
```

The application uses Firebase transactions when updating shared room state so competing clients do not simply overwrite each other's latest state. Firebase Anonymous Authentication is enabled in the Firebase project setup.

## 3. Multiplayer room flow

The intended room experience is:

1. A player creates an online room.
2. The room receives a four-character room code.
3. Other players enter that code to join directly.
4. Players share the same synchronized game state.
5. The online auction supports two or three seats/players.

Room codes help players find a room; they must not be treated as secure authentication. Production rules should verify the authenticated user and their membership in the room.

## 4. Auction rules agreed for online play

### Before the first bid

- Eligible players take turns.
- On their turn, a player may PASS or BID.
- If every eligible player passes, the current player is marked UNSOLD.

### After the first bid

- The auction becomes an active bidding round.
- A player who passed before the first bid may re-enter and bid.
- The current highest bidder is skipped while they remain the leader.
- Other active players take turns and may BID or FOLD.
- FOLD removes a player from this auction only; they may participate in the next player's auction.
- The highest bidder cannot press SOLD to finalize their own win.
- If all other active bidders fold, the system automatically sells the player to the highest bidder.

These rules apply to both two-player and three-player auction modes, with turn rotation based on the players eligible for the current player/position.

## 5. Mystery Player

Mystery Player is an existing feature and should be preserved during unrelated changes. The established design includes a mystery selection, a reduced opening price (described in the implementation discussion as 4% of the budget), hiding the identity after purchase, and a REVEAL action. Always inspect the current source before changing this feature; its detailed edge cases are controlled by the implementation.

## 6. Game data files

- `players.json`: player records used by the game.
- `matches.json`: match-related dataset.
- `careers.json`: career-related dataset.
- `stadiums.json`: stadium records.
- `tenaball.json`: Tenaball game dataset.
- `trivia.json`: trivia questions.
- `truefalse.json`: true/false questions.
- `fetch_players.py`: data collection utility. Inspect its source and dependencies before running it.

Do not rename fields, change IDs, or restructure these JSON files without tracing all references in the application.

## 7. Firebase configuration and data security

Firebase client configuration is in `firebase-config.js`. A copy of the supplied Realtime Database rules is stored in `database.rules.json`.

**Security note:** the supplied rules allow anyone to read/write under `rooms/<room>`. This is permissive and does not enforce room membership or validate game actions. Before production use, design and test restrictive rules or move sensitive validation to a trusted backend. The client must not be trusted to enforce auction fairness on its own.

Never commit Firebase service-account JSON, private keys, access tokens or other server-side credentials.

## 8. UI and design change policy

The project owner has requested that existing site structure and unrelated game logic be preserved. For future maintenance:

- Avoid redesigning or restructuring the full page unless explicitly requested.
- Keep existing game modes working.
- Make only the smallest changes needed for a requested feature or bug fix.
- Preserve existing theme behavior and responsive layout.
- Check color contrast in every theme, especially game names, labels and buttons.
- Keep animations smooth but avoid making controls slow or difficult to use.

## 9. Testing checklist

- [ ] Main page loads without console errors.
- [ ] All local JSON datasets load successfully.
- [ ] Local game mode still works.
- [ ] Create room and join by four-character code.
- [ ] Two-player online session synchronizes both clients.
- [ ] Three-player online session synchronizes all clients.
- [ ] PASS/PASS leads to UNSOLD.
- [ ] PASS followed by another player's BID allows the passer to re-enter.
- [ ] FOLD excludes the player only from the current auction.
- [ ] All opponents folding triggers automatic SOLD.
- [ ] Highest bidder cannot self-finalize SOLD.
- [ ] Mystery Player purchase and reveal still work.
- [ ] Theme switching and responsive layout work.
- [ ] Firebase rules are reviewed and tested.
- [ ] Vercel production deployment is checked after commits.

## 10. Handoff notes for the next developer

Before making changes, read `index.html` and search for the feature's actual functions and event handlers. The application has a substantial single-file implementation, so broad automated replacements are risky. Keep a backup or work in a feature branch, make small changes, inspect the diff, and test the affected flow in multiple browser sessions.

This document records project requirements and known setup details; the checked-in source code and live Firebase/Vercel configuration remain authoritative.
