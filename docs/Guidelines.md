# Guidelines

## How to contribute

1. Sign the [contributor agreement](files/form%20deed%20of%20transfer%20Book%20Zabbix.pdf),
   preferably electronically.
2. Fork the [Zabbix Book repository](https://github.com/penmasters/zabbix-book)
   on GitHub and clone your fork locally.
3. Choose the base branch in the official repository.

    | Contribution | Base branch |
    | --- | --- |
    | Development of the upcoming 9.0 edition | `main` |
    | Translation of the 8.0 edition | `translation/8.0/<locale>` (for example, `translation/8.0/nl`) |

    The English 8.0 edition is closed to contributions.

4. Create a working branch from the latest official base branch. The commands
   below use `main`. Substitute your base branch as needed. Run the first
   command once per clone to register the official repository as `upstream`.

    ```bash
    git remote add upstream https://github.com/penmasters/zabbix-book.git
    git fetch upstream
    git switch -c clarify-host-setup upstream/main
    ```

5. Make the edits and follow the
   [chapter writing rules](https://github.com/penmasters/zabbix-book/blob/main/how-to-rules-for-writing.md).
   Install the [MkDocs dependencies](https://github.com/penmasters/zabbix-book/blob/main/how-to-install-mkdocs.md),
   then run `make serve` from the repository root to preview your pages.
6. Commit your changes and push the working branch to your fork with
   `git push -u origin clarify-host-setup`. Open a pull request from that branch
   to the official base branch you chose in step 3. In the description, explain
   what changed and list the Zabbix version and environment you used if you
   tested a procedure.

## Writing and reviewing technical examples

- **State prerequisites and how to verify the result.** Mention relevant Zabbix
  versions, operating systems, permissions, and installed components. End a
  procedure with an observable result, such as a new value in *Latest data*.
- **Keep steps usable without screenshots.** Use the actual frontend labels
  and give the menu path in the text, for example `Data collection → Hosts`.
  Format commands and configuration as copyable code blocks and explain which
  values readers should replace.
- **Use sample data.** Replace credentials, API tokens, and private addresses
  with sample values in code and screenshots. Review the saved PNG before
  committing it.
- **Preview the changed pages.** Check headings, links, screenshots, and code
  blocks in MkDocs. For print, check whether screenshot labels and long command
  lines are readable at the final page size. On a translation branch, put the
  edits under the matching `docs/<locale>/` directory and preview the target
  locale with the [versioned build instructions](https://github.com/penmasters/zabbix-book/blob/main/how-to-install-mkdocs.md#build-and-validate-the-complete-selector-locally-the-hard-way).

## Adding images to the book

Save new screenshots as PNG files in a topic folder under the chapter folder.
Use the filename pattern `chXX.Y-topic-description.png`, where `XX` is the
chapter number and `Y` is the image number within the chapter. Link to the file
using a path relative to the Markdown page, including the `.png` extension.

Write alt text that conveys what the reader needs to know about the image. Add a
numbered caption below the image when the text refers to it by figure number.
Crop screenshots to the relevant area and check that labels are readable at the
size you choose.

### Choosing an image size

For new images, choose one of the shared size classes based on the amount of
detail the reader needs to see. These widths are upper limits. Images shrink to
fit narrower screens, keep their aspect ratio, and stay at or below their
original size.

### Screenshot resolution

After cropping, aim for a source image at least as wide as you expect it to
appear in the book. If your display can capture a sharper image, a source
around twice that width can keep small text crisp on high-density screens.
For example, for an `img-medium` screenshot intended to display at 640 px,
aim for at least 640 px in the source, or around 1,280 px if available.

For `img-full`, use the expected content width on a desktop as your reference.
Keep the original aspect ratio and check that labels remain readable at the
display size.

### Usage in Markdown

Add the class in braces immediately after the image link. A leading dot marks
it as a CSS class. The percentages in the illustrations show relative size steps.
See each example for the width limit MkDocs applies.

#### Extra small (`img-xs`)

![Placeholder covering 12.5% of the illustrated content area](assets/image-sizes/xs.svg)

Use it for status badges and small icons. Maximum width is 200 px.

```markdown
![MFA status badge](mfa/ch02.1-mfa-status.png){ .img-xs }
```

#### Small (`img-small`)

![Placeholder covering 25% of the illustrated content area](assets/image-sizes/small.svg)

Use it for menus and compact dialogs. Maximum width is 400 px.

```markdown
![Menu for selecting an MFA method](mfa/ch02.2-mfa-method-menu.png){ .img-small }
```

#### Medium (`img-medium`)

![Placeholder covering 50% of the illustrated content area](assets/image-sizes/medium.svg)

Use it for configuration panels and forms. Maximum width is 640 px.

```markdown
![MFA configuration form](mfa/ch02.3-mfa-settings.png){ .img-medium }
```

#### Large (`img-large`)

![Placeholder covering 75% of the illustrated content area](assets/image-sizes/large.svg)

Use it for larger configuration screens and graphs. Maximum width is 960 px.

```markdown
![User group configuration screen](mfa/ch02.4-mfa-user-group.png){ .img-large }
```

#### Full (`img-full`)

![Placeholder covering 100% of the illustrated content area](assets/image-sizes/full.svg)

Use it for wide dashboards, architecture diagrams, and full-screen views. Maximum width is the available content width.

```markdown
![Dashboard showing MFA adoption](mfa/ch02.5-mfa-dashboard.png){ .img-full }
```
