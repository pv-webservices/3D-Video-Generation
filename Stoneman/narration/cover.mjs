// Original static illustration for the English-caption review copy.
import {chromium} from 'playwright-core'
import {fileURLToPath} from 'node:url'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true})
try{
const p=await browser.newPage({viewport:{width:720,height:1280}})
await p.setContent(`<style>body{margin:0}svg{display:block}</style>
<svg xmlns="http://www.w3.org/2000/svg" width="720" height="1280" viewBox="0 0 720 1280">
<defs>
 <linearGradient id="sky" x2="0" y2="1"><stop stop-color="#edc3a3"/><stop offset=".46" stop-color="#ffdaa2"/><stop offset="1" stop-color="#fa6a37"/></linearGradient>
 <linearGradient id="fade" x2="0" y2="1"><stop stop-color="#121b31" stop-opacity="0"/><stop offset=".84" stop-color="#10192b"/><stop offset="1" stop-color="#10192b"/></linearGradient>
 <radialGradient id="light"><stop stop-color="#fff1b2"/><stop offset="1" stop-color="#ffcd7a" stop-opacity="0"/></radialGradient>
 <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".66" numOctaves="3" stitchTiles="stitch"/></filter>
 <g id="bird" fill="#452b34"><path d="M-15 -5Q-4 -6 0 1Q6 -5 18 -3Q6 -2 0 5Q-4 0 -15 -5"/></g>
</defs>
<path fill="#10192b" d="M0 0h720v1280H0z"/>
<path fill="url(#sky)" d="M0 0h720v800H0z"/>
<circle cx="393" cy="507" r="278" fill="url(#light)"/>
<circle cx="393" cy="507" r="122" fill="#fff3be"/>
<path fill="#ffe6ae" d="M0 271L46 261 73 262 108 274 135 269 195 278 252 282 0 283ZM720 312L628 305 601 293 587 296 571 288 552 293 532 305 502 305 448 312ZM263 530L301 523 328 514 346 520 373 523 415 528Z"/>
<path fill="#fca15e" d="M188 615L265 552 294 569 340 577 369 569 407 560 420 558 469 528 578 510 649 706H230Z"/>
<path fill="#d5724e" d="M112 644L291 603 322 589 387 616 422 601 456 595 524 557 572 647 201 745Z"/>
<path fill="#9d5252" d="M218 607L265 621 284 632 333 643 356 651 398 641 425 631 479 623 535 663 546 722 192 698Z"/>
<path fill="#f99449" d="M0 693L337 664 475 666 720 703V1004H0Z"/>
<path fill="#ffd17c" d="M393 665L353 687 365 705 427 723 459 742 461 757 432 775 321 809 252 877H58L170 812 342 768 401 744 389 734 336 707 333 689 350 679Z"/>
<path fill="#ab4741" d="M0 304L64 314 98 363 171 388 201 382 225 424 226 463 262 480 273 529 298 559 292 620 316 662 286 690 0 826Z"/>
<path fill="#ffac58" d="M67 318L98 363 173 387 202 381 229 424 230 462 267 478 279 538 300 559 292 621 319 661 307 659 280 616 290 558 260 525 250 487 209 464 219 427 190 404 160 407 82 378Z"/>
<path fill="#783a42" d="M0 347L102 405 131 444 161 434 201 462 176 543 231 562 251 625 283 638 259 717 0 823Z"/>
<path fill="#e0733b" d="M207 471L241 491 257 558 235 548 226 505ZM261 563L274 574 270 607 257 585ZM134 416L171 410 195 421 172 426Z"/>
<path fill="#bd4d36" d="M720 275L664 319 643 348 579 362 542 398 517 460 489 475 471 530 474 587 446 639 457 662 426 682 720 762Z"/>
<path fill="#ffbd64" d="M720 268L662 316 630 336 581 355 535 393 507 457 483 475 466 532 468 582 442 636 451 661 422 682 457 676 476 650 470 636 500 595 487 534 500 487 530 468 553 400 592 367 645 349Z"/>
<path fill="#823a3e" d="M720 367L606 391 587 447 543 480 527 526 502 555 523 621 485 655 451 682 602 733 720 764Z"/>
<path fill="#ea793e" d="M554 418L563 485 532 516 539 484ZM522 556L500 576 503 606 511 596ZM581 388L635 372 595 403Z"/>
<path fill="#422940" d="M0 390L64 443 101 456 101 538 126 566 143 563 182 604 186 644 227 666 238 692 272 712 180 718 115 786 0 825Z"/>
<path fill="#412739" d="M720 411L675 433 652 458 620 478 601 559 558 590 571 651 530 666 511 696 475 711 560 738 720 865Z"/>
<path fill="#20233a" d="M0 608L35 598 58 626 73 704 116 706 117 729 182 750 0 866ZM720 570L642 590 646 631 615 706 573 721 548 756 617 810 720 868Z"/>
<path fill="#763344" d="M0 745L52 756 14 782 114 776 152 788 89 804 0 857ZM720 751L602 726 541 751 514 782 433 840 720 952Z"/>
<path fill="#22233b" d="M0 861L163 835 229 856 276 859 322 832 489 797 520 801 539 779 720 814V1015H0Z"/>
<path fill="#232133" d="M18 754L63 708 86 733 91 755ZM243 757L270 749 282 759ZM122 785L148 761 165 764 179 782ZM515 747L524 736 568 731 584 754ZM481 804L516 776 541 786 542 813Z"/>
<path fill="#4a2836" d="M251 702L287 699 267 707ZM461 708L477 697 506 702 507 707ZM277 675L305 664 314 677Z"/>
<use href="#bird" transform="translate(320 375) rotate(8)"/><use href="#bird" transform="translate(366 346) rotate(-12) scale(.8)"/><use href="#bird" transform="translate(406 362) rotate(-15) scale(.58)"/>
<path fill="url(#fade)" d="M0 750h720v300H0z"/>
<path filter="url(#grain)" opacity=".115" d="M0 0h720v1280H0z"/>
<g fill="#201e31" text-anchor="middle">
 <text x="360" y="110" style="font:700 19px Arial;letter-spacing:5px">GEHLAUR  /  BIHAR</text>
 <text x="360" y="211" style="font:900 96px 'Arial Black',Arial;letter-spacing:-5px" textLength="610" lengthAdjust="spacingAndGlyphs">STONEMAN</text>
 <path stroke="#542936" stroke-width="2" d="M236 252h103m42 0h103"/><path d="M360 245l7 7-7 7-7-7Z"/>
</g>
</svg>`)
await p.screenshot({path:'work/ridge.png'})
}finally{await browser.close()}
