#!/usr/bin/env python
import re
import os
import sys
import shutil
import os.path
import subprocess


################################################################################
# https://github.com/rasbt/markdown-toclify
################################################################################

VALIDS = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_-&'

def read_lines(in_file):
    """Returns a list of lines from a input markdown file."""

    with open(in_file, 'r') as inf:
        in_contents = inf.read().split('\n')
    return in_contents


def remove_lines(lines, remove=('[[back to top]', '<a class="mk-toclify"')):
    """Removes existing [back to top] links and <a id> tags."""

    if not remove:
        return lines[:]

    out = []
    for l in lines:
        if l.startswith(remove):
            continue
        out.append(l)
    return out


def dashify_headline(line):
    """
    Takes a header line from a Markdown document and
    returns a tuple of the
        '#'-stripped version of the head line,
        a string version for <a id=''></a> anchor tags,
        and the level of the headline as integer.
    E.g.,
    >>> dashify_headline('### some header lvl3')
    ('Some header lvl3', 'some-header-lvl3', 3)
    """
    stripped_right = line.rstrip('#')
    stripped_both = stripped_right.lstrip('#')
    level = len(stripped_right) - len(stripped_both)
    stripped_wspace = stripped_both.strip()

    # character replacements
    replaced_colon = stripped_wspace.replace('.', '')
    replaced_slash = replaced_colon.replace('/', '')
    rem_nonvalids = ''.join([c if c in VALIDS
                             else '-' for c in replaced_slash])

    lowered = rem_nonvalids.lower()
    dashified = re.sub(r'(-)\1+', r'\1', lowered)  # remove duplicate dashes
    dashified = dashified.strip('-')  # strip dashes from start and end

    # exception '&' (double-dash in github)
    dashified = dashified.replace('-&-', '--')

    return [stripped_wspace, dashified, level]


def tag_and_collect(lines, id_tag=True, back_links=False, exclude_h=None):
    """
    Gets headlines from the markdown document and creates anchor tags.
    Keyword arguments:
        lines: a list of sublists where every sublist
            represents a line from a Markdown document.
        id_tag: if true, creates inserts a the <a id> tags (not req. by GitHub)
        back_links: if true, adds "back to top" links below each headline
        exclude_h: header levels to exclude. E.g., [2, 3]
            excludes level 2 and 3 headings.
    Returns a tuple of 2 lists:
        1st list:
            A modified version of the input list where
            <a id="some-header"></a> anchor tags where inserted
            above the header lines (if github is False).
        2nd list:
            A list of 3-value sublists, where the first value
            represents the heading, the second value the string
            that was inserted assigned to the IDs in the anchor tags,
            and the third value is an integer that reprents the headline level.
            E.g.,
            [['some header lvl3', 'some-header-lvl3', 3], ...]
    """
    out_contents = []
    headlines = []
    for l in lines:
        saw_headline = False

        orig_len = len(l)

        if l.startswith(('# ', '## ', '### ', '#### ', '##### ', '###### ')):
            l = l.lstrip()

            # comply with new markdown standards

            # not a headline if '#' not followed by whitespace '##no-header':
            if not l.lstrip('#').startswith(' '):
                continue
            # not a headline if more than 6 '#':
            if len(l) - len(l.lstrip('#')) > 6:
                continue
            # headers can be indented by at most 3 spaces:
            if orig_len - len(l) > 3:
                continue

            # ignore empty headers
            if not set(l) - {'#', ' '}:
                continue

            saw_headline = True
            dashified = dashify_headline(l)

            if not exclude_h or not dashified[-1] in exclude_h:
                if id_tag:
                    id_tag = '<a class="mk-toclify" id="%s"></a>'\
                              % (dashified[1])
                    out_contents.append(id_tag)
                headlines.append(dashified)

        out_contents.append(l)
        if back_links and saw_headline:
            out_contents.append('[[back to top](#table-of-contents)]')
    return out_contents, headlines


def positioning_headlines(headlines):
    """
    Strips unnecessary whitespaces/tabs if first header is not left-aligned
    """
    left_just = False
    for row in headlines:
        if row[-1] == 1:
            left_just = True
            break
    if not left_just:
        for row in headlines:
            row[-1] -= 1
    return headlines


def create_toc(headlines, hyperlink=True, top_link=False, no_toc_header=False):
    """
    Creates the table of contents from the headline list
    that was returned by the tag_and_collect function.
    Keyword Arguments:
        headlines: list of lists
            e.g., ['Some header lvl3', 'some-header-lvl3', 3]
        hyperlink: Creates hyperlinks in Markdown format if True,
            e.g., '- [Some header lvl1](#some-header-lvl1)'
        top_link: if True, add a id tag for linking the table
            of contents itself (for the back-to-top-links)
        no_toc_header: suppresses TOC header if True.
    Returns  a list of headlines for a table of contents
    in Markdown format,
    e.g., ['        - [Some header lvl3](#some-header-lvl3)', ...]
    """
    processed = []
    if not no_toc_header:
        if top_link:
            processed.append('<a class="mk-toclify" id="table-of-contents"></a>\n')
        processed.append('# Table of Contents')

    for line in headlines:
        if hyperlink:
            item = '%s- [%s](#%s)' % ((line[2]-1)*'    ', line[0], line[1])
        else:
            item = '%s- %s' % ((line[2]-1)*'    ', line[0])
        processed.append(item)
    processed.append('\n')
    return processed


def build_markdown(toc_headlines, body, spacer=0, placeholder=None):
    """
    Returns a string with the Markdown output contents incl.
    the table of contents.
    Keyword arguments:
        toc_headlines: lines for the table of contents
            as created by the create_toc function.
        body: contents of the Markdown file including
            ID-anchor tags as returned by the
            tag_and_collect function.
        spacer: Adds vertical space after the table
            of contents. Height in pixels.
        placeholder: If a placeholder string is provided, the placeholder
            will be replaced by the TOC instead of inserting the TOC at
            the top of the document
    """
    if spacer:
        spacer_line = ['\n<div style="height:%spx;"></div>\n' % (spacer)]
        toc_markdown = "\n".join(toc_headlines + spacer_line)
    else:
        toc_markdown = "\n".join(toc_headlines)

    body_markdown = "\n".join(body).strip()

    if placeholder:
        markdown = body_markdown.replace(placeholder, toc_markdown)
    else:
        markdown = toc_markdown + body_markdown

    return markdown


def output_markdown(markdown_cont, output_file):
    """
    Writes to an output file if `outfile` is a valid path.
    """
    if output_file:
        with open(output_file, 'w') as out:
            out.write(markdown_cont)


def markdown_toclify(input_file, output_file=None, github=False,
                     back_to_top=False, nolink=False,
                     no_toc_header=False, spacer=0, placeholder=None,
                     exclude_h=None):
    """ Function to add table of contents to markdown files.
    Parameters
    -----------
      input_file: str
        Path to the markdown input file.
      output_file: str (defaul: None)
        Path to the markdown output file.
      github: bool (default: False)
        Uses GitHub TOC syntax if True.
      back_to_top: bool (default: False)
        Inserts back-to-top links below headings if True.
      nolink: bool (default: False)
        Creates the table of contents without internal links if True.
      no_toc_header: bool (default: False)
        Suppresses the Table of Contents header if True
      spacer: int (default: 0)
        Inserts horizontal space (in pixels) after the table of contents.
      placeholder: str (default: None)
        Inserts the TOC at the placeholder string instead
        of inserting the TOC at the top of the document.
      exclude_h: list (default None)
        Excludes header levels, e.g., if [2, 3], ignores header
        levels 2 and 3 in the TOC.
    Returns
    -----------
    cont: str
      Markdown contents including the TOC.
    """
    raw_contents = read_lines(input_file)
    cleaned_contents = remove_lines(raw_contents, remove=('[[back to top]', '<a class="mk-toclify"'))
    processed_contents, raw_headlines = tag_and_collect(
                                            cleaned_contents,
                                            id_tag=not github,
                                            back_links=back_to_top,
                                            exclude_h=exclude_h,
                                            )

    leftjustified_headlines = positioning_headlines(raw_headlines)
    processed_headlines = create_toc(leftjustified_headlines,
                                     hyperlink=not nolink,
                                     top_link=not nolink and not github,
                                     no_toc_header=no_toc_header)

    if nolink:
        processed_contents = cleaned_contents

    cont = build_markdown(toc_headlines=processed_headlines,
                          body=processed_contents,
                          spacer=spacer,
                          placeholder=placeholder)

    if output_file:
        output_markdown(cont, output_file)
    return cont


################################################################################
# rez-specific functions
################################################################################

def convert_rezconfig_src_to_md(txt):
    lines = txt.split('\n')

    start = None
    end = None
    for i, line in enumerate(lines):
        if "__DOC_START__" in line:
            start = i
        elif "__DOC_END__" in line:
            end = i

    lines = lines[start:end + 1]
    assign_regex = re.compile("^([a-z0-9_]+) =")
    settings = {}

    # parse out settings and their comment
    for i, line in enumerate(lines):
        m = assign_regex.match(line)
        if not m:
            continue

        start_defn = i
        end_defn = i
        while lines[end_defn].strip() and not lines[end_defn].startswith('#'):
            end_defn += 1

        defn_lines = lines[start_defn:end_defn]
        defn_lines = [("    " + x) for x in defn_lines]  # turn into code block
        defn = '\n'.join(defn_lines)

        end_comment = i
        while not lines[end_comment].startswith('#'):
            end_comment -= 1

        start_comment = end_comment
        while lines[start_comment].startswith('#'):
            start_comment -= 1
        start_comment += 1

        comments = lines[start_comment:end_comment + 1]
        comments = [x[2:] for x in comments]  # drop leading '# '
        comment = '\n'.join(comments)

        varname = m.groups()[0]
        settings[varname] = (defn, comment)

    # generate md text
    md = []

    for varname, (defn, comment) in sorted(settings.items()):
        md.append("### %s" % varname)
        md.append("")
        md.append(defn)
        md.append("")
        md.append(comment)
        md.append("")

    md = '\n'.join(md)
    return md


def create_contributors_md(srcpath):
    aliases = {
        "allan.johns": "Allan Johns",
        "allan johns": "Allan Johns",
        "nerdvegas": "Allan Johns",
        "nerdvegas@gmail.com": "Allan Johns",
        "method": "Allan Johns",
        "rachel johns": "Allan Johns",
        "root": "Allan Johns",
        "(no author)": "Allan Johns",

        "phunter.nz": "Philip Hunter",
        "fpiparo": "Fabio Piparo"
    }

    instr = "insertions(+)"

    p = subprocess.Popen(["git", "log", "--shortstat"],
                         cwd=srcpath, stdout=subprocess.PIPE)
    out, _ = p.communicate()

    contributors = {}
    name = None

    for line in out.strip().split('\n'):
        line = line.strip()

        if line.startswith("Author:"):
            name = line.split(':', 1)[1]
            name = name.split('<', 1)[0].strip()
            name = aliases.get(name.lower()) or name
            name = ' '.join(x.capitalize() for x in name.split())
        elif instr in line:
            line = line.replace(',', ' ')
            parts = line.split()
            i = parts.index(instr)
            num = int(parts[i - 1])

            if name in contributors:
                contributors[name] += num
            else:
                contributors[name] = num

    md = []

    for name, num in sorted(contributors.items(), key=lambda x: x[1], reverse=True):
        line = "%s<br>" % name
        md.append(line)

    return '\n'.join(md)


def expand_content_links(content):
    regex = r.compile('\[\[([a-zA-Z_]+):([a-zA-Z_\-#]+)\]\]')

    def repl(m):
        label, anchor = m.groups()
        return "[%s](https://github.com/nerdvegas/rez/wiki/%s)" % (label, anchor)

    return regex.sub(repl, content)


################################################################################
# Main
################################################################################

if __name__ == '__main__':

    no_toc = [
        "Credits.md"
    ]

    path = os.path.dirname(os.path.abspath(__file__))
    rootpath = os.path.dirname(path)
    pagespath = os.path.join(rootpath, "pages")

    srcpath = os.getenv("REZ_SOURCE_DIR")
    if not srcpath:
        print >> sys.stderr, \
            "Must provide REZ_SOURCE_DIR which points at root of rez source clone"
        sys.exit(1)

    def do_replace(filename, token, md):
        srcfile = os.path.join(pagespath, "_%s.md" % filename)
        destfile = os.path.join(pagespath, "%s.md" % filename)

        with open(srcfile) as f:
            txt = f.read()

        txt = txt.replace(token, md)

        print "Writing %s..." % destfile
        with open(destfile, 'w') as f:
            f.write(txt)

    # generate markdown from rezconfig.py, add to _Configuring-Rez.md and write
    # out to Configuring-Rez.md
    filepath = os.path.join(srcpath, "src", "rez", "rezconfig.py")
    with open(filepath) as f:
        txt = f.read()

    md = convert_rezconfig_src_to_md(txt)
    do_replace("Configuring-Rez", "__REZCONFIG_MD__", md)

    # generate markdown contributors list, add to _Credits.md and write out to
    # Credits.md
    md = create_contributors_md(srcpath)
    do_replace("Credits", "__CONTRIBUTORS_MD__", md)

    # process each md file:
    # * adds TOC;
    # * replaces short-form content links like '[[here:Blah.md#Header]]' with full form;
    # * copies to the root dir.
    #
    for name in os.listdir(pagespath):
        if not name.endswith(".md") or name.startswith('_'):
            continue

        print "Processing %s..." % name

        src = os.path.join(pagespath, name)
        dest = os.path.join(rootpath, name)

        if name in no_toc:
            shutil.copyfile(src, dest)
            continue

        content = markdown_toclify(input_file=src,
                                   no_toc_header=True,
                                   github=True)

        #content = expand_content_links(content)

        output_markdown(content, dest)
