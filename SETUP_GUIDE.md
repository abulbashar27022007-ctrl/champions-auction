# Setup and Handoff Guide

## Download the project

Use GitHub's **Code → Download ZIP**, or clone the repository:

```bash
git clone https://github.com/abulbashar27022007-ctrl/champions-auction.git
cd champions-auction
```

## Run locally

This is a static browser application with JSON data files and Firebase connectivity. Run a local static server from the repository root. For example, if Python 3 is installed:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000` in a browser. Keep the JSON files in the repository root unless the code is updated to use different paths.

## Firebase project

The current Firebase project is `play-auction`. The web configuration is in `firebase-config.js`. The app uses Realtime Database and the project setup has Anonymous Authentication enabled.

To work on a separate Firebase environment:
1. Create or select a Firebase project.
2. Enable Realtime Database.
3. Enable Anonymous Authentication if the app's current authentication flow requires it.
4. Update the web configuration in `firebase-config.js`.
5. Review and deploy appropriate database rules.
6. Test room creation and joining with multiple browser sessions.

Do not copy production data into a test project unless authorized. Do not share private service-account keys.

## Firebase Rules

`database.rules.json` is included as a record of the rules supplied during setup. It is permissive under `rooms` and should not be treated as a secure production policy. Review the live rules in Firebase Console before deployment. Design rules around authenticated room membership and validated data; test them with the Firebase Rules Playground or Emulator.

## Vercel deployment

The production website is hosted at https://playfootballauction.vercel.app/. The repository is connected to Vercel. Confirm the configured production branch and build settings in the Vercel dashboard. For a static site whose entry file is `index.html`, the repository root is generally the deployment root. Verify the deployment after each relevant commit.

## Recommended workflow for future developers

1. Create a feature branch.
2. Read the relevant code in `index.html` and any JSON/configuration dependencies.
3. Make a focused change; preserve unrelated features and page structure.
4. Review the diff for accidental data/config changes.
5. Test locally, including two or three separate online clients for multiplayer work.
6. Confirm Firebase rules and Vercel deployment.
7. Merge only after the relevant tests pass.

## Before handing the project to someone else

Provide this repository plus:
- The live website URL.
- Access to the Vercel project, granted separately by its owner.
- Appropriate Firebase project access, granted separately by its owner.
- A clear note that the Firebase web config is client-side and database security must be enforced by rules/backend.
- Any external assets or credentials that are not included in this repository, transferred securely and only when needed.

Never put passwords, access tokens, private keys or service-account credentials into the ZIP or source repository.
