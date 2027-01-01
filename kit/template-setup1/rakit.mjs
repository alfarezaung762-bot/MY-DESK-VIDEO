// node rakit.mjs [label | dilihat "<yang terlihat>" | suara | uji 5.9,14.7]   Mesinnya di kit/setup1/rakit.mjs.
import { rakit } from "../../../kit/setup1/rakit.mjs";
await rakit(import.meta.url, process.argv.slice(2));
