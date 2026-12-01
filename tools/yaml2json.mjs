// Parse recipe.yaml with js-yaml (the library txAdmin uses) and print it as JSON.
import fs from 'node:fs';
import yaml from 'js-yaml';

const doc = yaml.load(fs.readFileSync(process.argv[2], 'utf8'));
if (!doc || !Array.isArray(doc.tasks)) {
    console.error('recipe has no tasks array');
    process.exit(1);
}
process.stdout.write(JSON.stringify(doc));
