// Run the recipe's SQL against a real MySQL/MariaDB server, the way txAdmin's recipe engine does:
// mysql2 with multipleStatements, a fresh utf8 database, then one query per query_database task, in order.
//
// Input: the --sql-out file from run_recipe.py (each task's SQL after a "-- >>> <file>" marker).
// Usage: node tools/test_sql.mjs <server.sql> [host] [port] [user] [password]
// Use a throwaway server: the test database `qbox_pack_sqltest` is dropped and recreated.
import fs from 'node:fs';
import mysql from 'mysql2/promise';

const [file, host = '127.0.0.1', port = '3399', user = 'root', password = ''] = process.argv.slice(2);
const DB = 'qbox_pack_sqltest';

const parts = fs.readFileSync(file, 'utf8').split(/^-- >>> /m).slice(1).map((p) => {
    const nl = p.indexOf('\n');
    return { name: p.slice(0, nl).trim(), sql: p.slice(nl + 1) };
});

const conn = await mysql.createConnection({ host, port: Number(port), user, password, multipleStatements: true });
await conn.query(`DROP DATABASE IF EXISTS \`${DB}\``);
await conn.query(`CREATE DATABASE IF NOT EXISTS \`${DB}\` CHARACTER SET utf8 COLLATE utf8_general_ci`);
await conn.query(`USE \`${DB}\``);

let failed = 0;
for (const { name, sql } of parts) {
    try {
        await conn.query(sql);
        console.log(`ok    ${name}`);
    } catch (e) {
        failed++;
        console.log(`FAIL  ${name}\n      ${e.code}: ${e.message.slice(0, 300)}`);
        break; // txAdmin stops at the first failed task too
    }
}
const [tables] = await conn.query('SELECT COUNT(*) AS n FROM information_schema.tables WHERE table_schema = ?', [DB]);
console.log(`\n${parts.length} SQL tasks, ${failed} failed, ${tables[0].n} tables created`);
await conn.end();
process.exit(failed ? 1 : 0);
