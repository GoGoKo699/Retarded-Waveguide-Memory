import fs from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { chromium } from 'playwright';

const revision = process.env.CHECKED_REVISION;
const repository = process.env.GITHUB_REPOSITORY;
if (!/^[0-9a-f]{40}$/.test(revision)) throw new Error('Missing pinned revision');
const tree = execFileSync('git', ['-C', 'checked', 'rev-parse', revision + '^{tree}'], {encoding:'utf8'}).trim();
const paths = execFileSync('git', ['-C', 'checked', 'ls-tree', '-r', '--name-only', revision], {encoding:'utf8'})
  .trim().split('\n').filter(path => /\.md$/i.test(path));
const viewports = [{width:1440,height:1000},{width:760,height:1000}];
await fs.mkdir('review', {recursive:true});
const report = {repository, revision, tree, viewports, pages:[], errors:[]};
const browser = await chromium.launch({headless:true});
try {
  for(const viewport of viewports) {
    const context = await browser.newContext({viewport, colorScheme:'light'});
    const page = await context.newPage();
    for(const path of paths) {
      const source = await fs.readFile('checked/' + path,'utf8');
      const expected = (source.match(/\$`[^`\n]+`\$/g) || []).length
        + (source.match(/^```math\s*$/gm)||[]).length;
      const url = 'https://github.com/' + repository + '/blob/' + revision + '/' + path;
      for(let attempt=0; attempt<2; attempt++) {
        const res = await page.goto(url,{waitUntil:'domcontentloaded',timeout:35000});
        if(res?.status() === 200) break;
        if(attempt===1 || ![502,503,504].includes(res?.status())) throw new Error(url + ' HTTP ' + res?.status());
      }
      await page.waitForFunction(expected => {
        const article=document.querySelector('article.markdown-body');
        if(!article) return false;
        const hosts=[...article.querySelectorAll('math-renderer')];
        const failure=article.querySelector('merror,[data-mjx-error],.katex-error,math-renderer .flash-error');
        return failure || (hosts.length===expected && hosts.every(h=>h.querySelector('math')));
      },expected,{timeout:30000}).catch(()=>{});
      const observed = await page.evaluate(() => {
        const article = document.querySelector('article.markdown-body');
        if(!article) return {absent:true};
        const hosts = [...article.querySelectorAll('math-renderer')];
        const articleRect=article.getBoundingClientRect();
        const captures=hosts.map(host => {
          const math=host.querySelector('math');
          const bounds=host.getBoundingClientRect();
          const boxes = [...(math?.querySelectorAll('mi,mo,mn,mtext,ms') ?? [])]
            .map(node => node.getBoundingClientRect()).filter(rect => rect.width && rect.height);
          const mathWidth = boxes.length ? Math.max(...boxes.map(rect => rect.right)) -
            Math.min(...boxes.map(rect => rect.left)) : 0;
          const mathHeight = boxes.length ? Math.max(...boxes.map(rect => rect.bottom)) -
            Math.min(...boxes.map(rect => rect.top)) : 0;
          return {mathml:math?.outerHTML ?? null, width:bounds.width,
            left:bounds.left-articleRect.left, right:articleRect.right-bounds.right,
            mathWidth, mathHeight, layoutIssue:math?.getAttribute('display')==='block' &&
              (!boxes.length || mathWidth>article.clientWidth+4 || mathHeight>Math.max(200,3*mathWidth))};
        });
        return {captured:captureCount(captures), viewportWidth:innerWidth, width:article.clientWidth,
          articleOverflow:article.scrollWidth>article.clientWidth+3, captures,
          errors:[...article.querySelectorAll('merror,[data-mjx-error],.katex-error,math-renderer .flash-error')].map(node=>node.textContent)};
        function captureCount(captures){return captures.filter(x=>x.mathml).length;}
      });
      if(observed.viewportWidth!==viewport.width || observed.captured!==expected ||
         observed.errors?.length || observed.articleOverflow ||
         observed.captures?.some(x=>x.left < -3 || x.right < -3 || x.layoutIssue))
        report.errors.push({path,viewport,expected,captured:observed.captured,
          details:observed.errors,articleOverflow:observed.articleOverflow,
          mathOverflow:observed.captures?.filter(x=>x.left < -3 || x.right < -3 || x.layoutIssue).length});
      const image=path.replaceAll('/','-')+'-'+viewport.width+'.png';
      await page.screenshot({path:'review/'+image,fullPage:true,timeout:30000});
      report.pages.push({path,url,viewport,expected,image,...observed});
      console.log(viewport.width,path,expected,observed.captured,observed.errors?.length,observed.articleOverflow);
    }
    await context.close();
  }
} catch(err) {
  report.errors.push({error:err.message});
} finally {
  await browser.close();
  await fs.writeFile('review/render-report.json',JSON.stringify(report,null,2)+'\n');
  console.log(JSON.stringify(report.errors));
  if(report.errors.length) process.exitCode=1;
}
