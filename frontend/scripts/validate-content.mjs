import { articles } from '../src/data/articles.js';

const errors = [];
const seenSlugs = new Set();

for (const [index, article] of articles.entries()) {
  const label = `Article #${index + 1}`;

  for (const field of ['slug', 'title', 'category', 'excerpt', 'metaDescription', 'author', 'status']) {
    if (typeof article[field] !== 'string' || !article[field].trim()) {
      errors.push(`${label}: missing or empty ${field}`);
    }
  }

  if (article.slug) {
    if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(article.slug)) {
      errors.push(`${label}: slug must use lowercase words separated by hyphens (${article.slug})`);
    }
    if (seenSlugs.has(article.slug)) errors.push(`${label}: duplicate slug "${article.slug}"`);
    seenSlugs.add(article.slug);
  }

  if (article.metaDescription && article.metaDescription.length > 160) {
    errors.push(`${label} (${article.slug}): metaDescription is ${article.metaDescription.length} characters; keep it at 160 or fewer`);
  }

  if (article.status && !['draft', 'published', 'archived'].includes(article.status)) {
    errors.push(`${label} (${article.slug}): unsupported status "${article.status}"`);
  }

  if (article.status === 'published' && !article.publishedAt) {
    errors.push(`${label} (${article.slug}): published articles need publishedAt`);
  }

  if (!Array.isArray(article.body) || article.body.length === 0) {
    errors.push(`${label} (${article.slug}): body must contain at least one section`);
  } else {
    article.body.forEach((section, sectionIndex) => {
      if (!Array.isArray(section) || section.length < 2 || !section[0]?.trim() || !section[1]?.trim()) {
        errors.push(`${label} (${article.slug}): body section ${sectionIndex + 1} needs a heading and paragraph`);
      }
    });
  }
}

if (errors.length) {
  console.error('Content validation failed:');
  for (const error of errors) console.error(`- ${error}`);
  process.exitCode = 1;
} else {
  console.log(`Content validation passed: ${articles.length} article records checked.`);
}
