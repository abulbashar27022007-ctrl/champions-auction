# Champions Auction

**Live website:** https://playfootballauction.vercel.app/  
**GitHub repository:** https://github.com/abulbashar27022007-ctrl/champions-auction  
**Firebase project:** `play-auction`

Champions Auction is a browser-based football player auction game. The project is deployed on Vercel and uses Firebase Realtime Database for online room state synchronization.

## Project contents

| File | Purpose |
|---|---|
| `index.html` | Main application: interface, styling, game screens and client-side game logic |
| `firebase-config.js` | Firebase web-app configuration |
| `database.rules.json` | Documented Realtime Database rules snapshot; compare with the live Firebase Console before applying |
| `players.json` | Player data |
| `matches.json` | Match data |
| `careers.json` | Career-related game data |
| `stadiums.json` | Stadium data |
| `tenaball.json` | Tenaball game data |
| `trivia.json` | Trivia questions |
| `truefalse.json` | True/False questions |
| `fetch_players.py` | Python utility for collecting player data |

## Main capabilities and project decisions

- Football player auction gameplay with squad, budget and player-position constraints.
- Online rooms synchronized through Firebase Realtime Database.
- Four-character room codes; the intended online flow allows players to join directly using the code, without host approval.
- Two-player and three-player online auction modes.
- Auction turn rules: before the first bid, eligible players act in turn and may PASS or BID. If everyone passes, the player is UNSOLD. After the first bid, other eligible players may BID or FOLD. A player who passed before the first bid remains eligible to return after bidding starts. FOLD applies only to the current auction. The leading bidder cannot finalize SOLD; when all other active bidders fold, the player is sold automatically.
- Mystery Player flow: mystery selection, reduced opening price and reveal after purchase are part of the existing game design. Preserve this flow when modifying auction logic.
- Theme options and responsive browser UI are implemented in the main HTML file.

> The exact current behavior is defined by the committed source code. Treat this document as a guide, and verify behavior in the live site before making changes.

## Local development

1. Download or clone this repository.
2. Serve the repository root with a local static web server. Do not rely on opening `index.html` directly if browser security blocks JSON or Firebase requests.
3. Keep all JSON data files at the paths expected by `index.html`.
4. Check `firebase-config.js` and Firebase Console settings if connecting to a different Firebase project.
5. Test both local and online modes in separate browser sessions.

## Deployment

The production site is hosted on Vercel. The repository root contains the application entry point, `index.html`. A push to the production branch may trigger a Vercel deployment depending on the project's Vercel Git integration and deployment settings.

## Firebase setup

- Firebase project ID: `play-auction`
- Realtime Database URL: `https://play-auction-default-rtdb.firebaseio.com`
- The app uses Firebase web configuration from `firebase-config.js`.
- Firebase Anonymous Authentication has been enabled for the project according to the project setup.
- Realtime Database room data is stored under `rooms/<room-code>/state` in the current multiplayer implementation.

### Important security warning

The included `database.rules.json` is the rules snippet supplied during project setup. It permits read/write access to room nodes for any client that can reach the database. It is suitable only as a record of the current development configuration, **not as a hardened production security policy**. Before public use, validate authenticated users, room membership, allowed state transitions and data shape in Firebase Security Rules or a trusted backend. Do not assume that a room code is an authorization mechanism.

Firebase web API keys are identifiers used by client apps, not server secrets. Security must be enforced with Firebase Authentication, Security Rules and appropriate backend validation. Never place service-account private keys or other server credentials in this repository.

## Working safely on this project

- Read the current implementation before editing.
- Preserve the existing page structure, visual design and unrelated game modes.
- Make narrowly scoped changes and avoid replacing the whole application.
- Keep JSON schemas compatible with the code that consumes them.
- Test room creation, joining, reconnection, two-player and three-player flows after multiplayer changes.
- Verify Mystery Player behavior separately after auction changes.
- Check the Firebase Console rules and Vercel deployment status; a Git commit alone does not prove that production behavior has been tested.

## Further documentation

See [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md), [SETUP_GUIDE.md](SETUP_GUIDE.md) and [database.rules.json](database.rules.json).
