# Some guidelines when writing chapters

## Choose the correct branch

- Target `main` for development of the upcoming 9.0 edition.
- Target `translation/8.0/<locale>` for 8.0 translation work, where `<locale>`
  matches the translation directory, such as `de`, `fr`, or `pt_BR`. Do not
  change the English source on a translation branch.
- A translation branch may exist before that language is ready for the website.
  Website publication is controlled separately in `.github/docs-versions.yml`.

The English 8.0 edition is closed to contributions.

Published edition tags are immutable. Never base a pull request on an attempt to
rewrite or move `v8.0-1`, `v8.0-1-<locale>.1`, or any later publication tag.

## What data formats do we accept ?

- We prefer you clone the project and deliver us your text in Markdown.
- However if you are not familiar with MkDocs and / or Markdown you can deliver us a document in .doc(x)
  or .pages with all needed text and screenshots we will convert it to .md for you

## Meta description

Just above the header add a short description that web crawlers can use.

```` markdown
    ```
    description: |
        A short description of a few lines preferably around 150-200 words.
    tags: [beginner, advanced, expert] #Add one of these tags so that reader knows what level of knowledge is required.
    ```
````


## headings and Capitalisation

Always start with # followed by the name of the chapter starting with a Capital.
After and before the heading keep 1 line open for readability.

Example:

```markdown
# Document title: The first heading should be a level-one heading.

Ideally the same or nearly the same as the filename.

# Chapter 1

## Chapter 2

### Chapter 3
```

---

## Character line limit

Markdown content follows the residual convention of an 80-character line limit.

**Exceptions:**

Exceptions to the 80-character rule include:

- Links
- Tables
- Headings
- Code blocks

When creating lists use `**` before and after so it's in **_bold_**

Example :

```text
- **First** : my first item
- **Second** : my second item
```

## Trailing whitespaces

Don’t use trailing whitespace. Use a trailing backslash to break lines.

**Example:**

```ascii
For some reason I just really want a break here,\
though it's probably not necessary.
```

---

## Add emphasis on a word

When you want to place special emphasis on a word use \` before and after the word
so it looks like `my special word`.

## Tables

Try to avoid tables, lists are preferred over tables.
When you create a table always try to align the text in the table to the left.

This can be done with :---- as can be seen in next example

| column 1 | column 2 | column 3 |
| :------- | :------- | :------- |
|          |          |          |

---

## Adding images

See [Adding images to the book](docs/Guidelines.md#adding-images-to-the-book)
for file naming, relative paths, alt text, screenshot resolution, and examples
of the shared image classes.

## Code blocks

Always use 4 spaces for code blocks and add what kind of code you used:

**Example:**

````markdown
    ```python
    print("This is a code block")
    ```
````

When creating info blocks always use ???+ info followed with a white line and
the code in a block with 4 spaces

**Example:**

````markdown
???+ info my info block

    ```
    Bla bla my very informative
    block of text
    ```
````
## Ending the Chapter

End the chapter always with a:

## Conclusion

A short conclusion to explain to the readers what they have learned in this
chapter.

## Questions

- Add a list with questions so that the reader can reflect on the topic.

## Useful URLs

- Add a list with useful URLs to point the reader to more info about this topic.

## Links

If you like to add a URL always put the URI between [] followed by the same URI
again between ().
This will make it easy to click the links online but also later to see the URI in
the book.

**Example:**

```markdown
[https://my-urul.com](https://my-url.com)
```

## Subject index

The two subject indexes are generated from `index/en.yml`, using the topic
allocation in the `nav` section of `mkdocs.yml`. Do not edit
`docs/subject-index-fundamentals.md`, `docs/subject-index-advanced.md`, or the
index selection page at `docs/subject-index.md` directly.

Index concepts and useful tasks rather than every occurrence of a word. Prefer
the section where a concept is explained, configured, or troubleshot. Use a
page range only for one uninterrupted procedure.

Main entries should normally be nouns, such as `proxy groups`, `triggers`, or
`preprocessing`. Subentries and locator labels should be short reader actions,
such as `configuring`, `monitoring`, or `troubleshooting`.

After changing the index, generate and validate it with:

```bash
python3 tools/build_subject_index.py
python3 tools/build_subject_index.py --check
```

The validation rejects missing pages, missing heading anchors, duplicate terms,
undefined cross-references, and stale generated output.

## The two books

`mkdocs.yml` declares the contents of *The Zabbix Book: Fundamentals* and
*The Zabbix Book: Advanced* under `nav`. The small book metadata lives under
`extra.books`.

Numbered chapters start at Chapter 01. Keep the existing chapter and figure
numbers, and keep each topic under its matching chapter number. Keep existing
topic filenames so that published links continue to work.

Getting started is unnumbered in both books and uses the same Markdown pages.
Its navigation list is shared through the `getting_started` YAML anchor. All
other topics must appear in exactly one book. Add every new chapter section to
one book; the build rejects duplicate or unassigned topics.

Each book overview includes its contents, subject index, and a link to its own
print version. Cross-book references in print link to the topic on the website;
they do not repeat it in the other book.

In chapter text, refer to *The Zabbix Book: Fundamentals* and
*The Zabbix Book: Advanced* by title. Keep these references in the Markdown
source so that they also appear in the printed books.

To preview the development changes alongside the unchanged published edition:

```bash
python3 tools/build_subject_index.py --check
python3 tools/build_versioned_site.py --current-version main --output .build/site
python3 tools/validate_versioned_site.py .build/site
```

## reference

- [https://google.github.io/styleguide/docguide/style.html](https://google.github.io/styleguide/docguide/style.html)
- [https://peps.python.org/pep-0008/](https://peps.python.org/pep-0008/)
