"""Correction: split Articles 100 and 181 of the Constitution of 7 June 2018 out of Articles 99 and 180.

Run from the repository root, with standard-library Python 3.10 or later (plus git):

    python -X utf8 tools/constitution/append.py            # write the files
    python -X utf8 tools/constitution/append.py --commit   # ... and commit them on HEAD

The text of the 2018 Constitution in constitution/ was read from the promulgated copy (scan, 59 p.; see commit
8565f6d8). The scan's text layer reads the headings of Articles 100 and 181 as "Articlel00" and "Articlel81" inside
the preceding paragraph, so constitution/article-099.md and constitution/article-180.md also held the whole of
Articles 100 and 181, and the repository had no file for either. The article numbering (99, 101; 180, 182) and the
Constitute Project's translation of the 2018 text (Art. 100: candidacies sponsored by a group of 200 persons;
Art. 181: the finance bill at the April session) confirm where each begins.

What it does: reads the two files from HEAD, cuts each at the misread heading, and writes article-099.md and
article-100.md, article-180.md and article-181.md in the repository's layout ("# Article N", a blank line, the
paragraphs). Every character of the text is kept; only the misread heading word is replaced by the new file's
heading. It checks that the four files hold exactly the words of the two old files less those two headings.
--commit: one commit, authored as the 2018 Constitution was (noon Africa/Bujumbura on 2018-06-07), Kind:
correction; committer Lexifina, dated now, never earlier than HEAD's committer date.
"""
import argparse
import datetime as dt
import os
import subprocess
import sys

CUTS = [('099', '100', 'Articlel00 '), ('180', '181', 'Articlel81 ')]
SOURCE = ('https://web.archive.org/web/20210424131712id_/http://medialibrary.uantwerpen.be/oldcontent/container49546/'
          'files/Burundi/Constitution/Constitution%20070618.pdf')
SUPERSEDES = '8565f6d81f0191c4b347f8ad9593f4381b8053b4'


def git(*a, env=None) -> str:
    return subprocess.run(['git', *a], check=True, capture_output=True, env=env).stdout.decode('utf-8')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    files = []
    for old, new, mark in CUTS:
        text = git('show', f'HEAD:constitution/article-{old}.md')
        if text.count(mark) != 1:
            sys.exit(f'article-{old}.md: expected one "{mark.strip()}"')
        head, tail = text.split(mark)
        first = head.rstrip() + '\n'
        second = f'# Article {int(new)}\n\n' + tail.lstrip()
        if (first + second).split() != text.replace(mark, f'# Article {int(new)} ').split():
            sys.exit(f'article-{old}.md: the split lost or changed text')
        for n, t in ((old, first), (new, second)):
            path = f'constitution/article-{n}.md'
            os.makedirs('constitution', exist_ok=True)
            with open(path, 'w', encoding='utf-8', newline='\n') as f:
                f.write(t)
            files.append(path)
    print('4/4 files written; text of article-099.md and article-180.md kept word for word')
    if a.commit:
        now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        head = dt.datetime.fromisoformat(git('log', '-1', '--format=%cI').strip())
        when = max(now, head + dt.timedelta(seconds=1))
        env = dict(os.environ, GIT_AUTHOR_NAME='Constitution de la République du Burundi du 7 juin 2018',
                   GIT_AUTHOR_EMAIL='constitution-de-la-republique-du-burundi-du-7-juin-2018@constitution-burundi.invalid',
                   GIT_AUTHOR_DATE='2018-06-07T12:00:00+02:00', GIT_COMMITTER_DATE=when.isoformat())
        git('add', '--sparse', *files, 'tools/constitution/append.py')
        msg = ('Correction: Constitution of 2018, Articles 100 and 181 split out of Articles 99 and 180\n\n'
               'The scan\'s text layer read the headings of Articles 100 and 181 as "Articlel00" and "Articlel81"\n'
               'inside the paragraph before them, so article-099.md and article-180.md also held those Articles and\n'
               'neither had a file. Each now has its own file; no word of the text changes.\n\n'
               'tools/constitution/append.py recreates this commit.\n\n'
               'Kind: correction\nKind: constitution\nIn-force: 2018-06-07\n'
               'Corrects: constitution 2018-06-07..\n'
               f'Supersedes: {SUPERSEDES}\n'
               'Reason: Article headings misread by the scan\'s text layer; two Articles merged into the ones before\n'
               'Act-path: constitution\n'
               'Files: ' + ' '.join(files) + '\n'
               f'Source: {SOURCE}\n')
        git('-c', 'user.name=Lexifina', '-c', 'user.email=burundi-law@lexifina.com', 'commit', '-q', '-m', msg,
            env=env)
        print(git('log', '-1', '--format=%H').strip())


if __name__ == '__main__':
    main()
