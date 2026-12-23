# npm dependency verification

On 2026-12-23, `bash update_dependencies.sh` passed with Node 26.15.1 and npm 11.21.3.
All ten direct requirements matched the latest registry releases. The strict peer install,
manifest policy check and clean `npm ci` passed. The audit reported zero vulnerabilities.

After the clean install, `npm run check` passed with TypeScript 7.1.2, Oxlint 1.99.0,
oxlint-tsgolint 7.1.2000 and Prettier 3.10.3. These versions describe this run.
The manifest keeps open-ended minimums.

The earlier TS18003 failure came from an empty secondary TypeScript project. The check script
now skips that project when tests and tools have no TypeScript inputs. It also skipped Node
tests because no files matched `tests/test_*.mjs`. No production build is declared.
