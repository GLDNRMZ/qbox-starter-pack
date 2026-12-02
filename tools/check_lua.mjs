// Syntax-check every .lua file under the given folders (default: overrides/) with luaparse (Lua 5.4 mode).
// FiveM's Lua adds a few extensions (backtick hashes, compound assignment `+=`, safe navigation),
// which are stripped before parsing so they don't count as errors.
import fs from 'node:fs';
import path from 'node:path';
import luaparse from 'luaparse';

const roots = process.argv.slice(2);
if (!roots.length) roots.push(path.join(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '..', 'overrides'));

function* walk(dir) {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
        const p = path.join(dir, e.name);
        if (e.isDirectory()) yield* walk(p);
        else if (e.name.endsWith('.lua')) yield p;
    }
}

function cfxToStd(src) {
    return src
        .replace(/`[^`\n]*`/g, '0')                              // `joaat` literals
        .replace(/([\w\]\)])\s*([+\-*\/]|\.\.)=(?!=)/g, '$1 = $1 $2 ') // a += b  ->  a = a + b
        .replace(/\?\./g, '.')                                   // a?.b -> a.b
        .replace(/<\s*(const|close)\s*>/g, '');                  // Lua 5.4 local attributes (luaparse knows 5.3)
}

let files = 0, bad = 0;
for (const root of roots) {
    for (const f of walk(root)) {
        files++;
        try {
            luaparse.parse(cfxToStd(fs.readFileSync(f, 'utf8')), { luaVersion: '5.3', comments: false });
        } catch (e) {
            bad++;
            console.log(`SYNTAX ${f}:${e.line}:${e.column} ${e.message}`);
        }
    }
}
console.log(`${files} lua files checked, ${bad} with syntax errors`);
process.exit(bad ? 1 : 0);
