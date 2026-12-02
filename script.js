(function () {
    'use strict';
    var PARTS = window.SVG_PARTS || {};
    var NS = 'http://www.w3.org/2000/svg';
    var LAYERS = [
        { key: 'plato', cls: 'layer--pedestal', delay: 0.12, oy: '50% 78%' },
        { key: 'piso1', cls: 'layer--bottom', delay: 0.92, oy: '50% 66%' },
        { key: 'piso2', cls: 'layer--middle', delay: 1.72, oy: '50% 48%' },
        { key: 'piso3', cls: 'layer--top', delay: 2.52, oy: '50% 30%' },
        { key: 'piso4', cls: 'layer--topper', delay: 3.30, oy: '50% 15%' }
    ];
    var FLOWERS = [
        { zone: 'back', left: '-2%', bottom: '4%', width: '26%', rotate: '-9deg', delay: 2.85, sway: '-0.4s' },
        { zone: 'back', right: '-3%', bottom: '2%', width: '24%', rotate: '11deg', delay: 3.0, sway: '-1.1s' },
        { zone: 'front', left: '6%', bottom: '-3%', width: '19%', rotate: '7deg', delay: 3.3, sway: '-0.7s' },
        { zone: 'front', right: '7%', bottom: '-4%', width: '18%', rotate: '-8deg', delay: 3.48, sway: '-1.4s' },
        { zone: 'front', left: '41%', bottom: '-7%', width: '14%', rotate: '-2deg', delay: 3.7, sway: '-0.2s' }
    ];
    var LILIES = [
        { zone: 'back', left: '1%', bottom: '25%', width: '24%', rotate: '-7deg', delay: 2.9, sway: '-0.6s' },
        { zone: 'back', right: '0%', bottom: '23%', width: '23%', rotate: '8deg', delay: 3.05, sway: '-1.3s' }
    ];
    var PETALS = [
        { origin: '100px 78px', delay: '0.16s' },
        { origin: '100px 96px', delay: '0s' },
        { origin: '100px 100px', delay: '0.06s' },
        { origin: '100px 100px', delay: '0.1s' }
    ];

    var uid = 0;
    function namespace(markup) {
        return markup
            .replace(/id="([^"]+)"/g, function (m, id) {
                return 'id="p' + uid + '_' + id + '"';
            })
            .replace(/url\(#([^)]+)\)/g, function (m, id) {
                return 'url(#p' + uid + '_' + id + ')';
            });
    }
    function mountFlower(spec, svg, className) {
        var flower = document.createElement('div');
        flower.className = className;
        flower.style.left = spec.left || 'auto';
        flower.style.right = spec.right || 'auto';
        flower.style.bottom = spec.bottom;
        flower.style.width = spec.width;
        flower.style.setProperty('--r', spec.rotate);
        flower.style.setProperty('--d', spec.delay + 's');
        flower.style.setProperty('--sd', spec.sway);
        var inner = document.createElement('div');
        inner.className = 'flower-inner';
        inner.appendChild(svg);
        flower.appendChild(inner);

        return flower;
    }

    function parseSvg(markup, viewBox) {
        var tpl = document.createElement('template');
        tpl.innerHTML = markup.trim();
        var svg = tpl.content.querySelector('svg');
        if (!svg) return null;

        svg.removeAttribute('width');
        svg.removeAttribute('height');
        if (viewBox) svg.setAttribute('viewBox', viewBox);
        svg.setAttribute('preserveAspectRatio', 'xMidYMid meet');
        svg.setAttribute('aria-hidden', 'true');
        svg.setAttribute('focusable', 'false');
        return svg;
    }
    var cake = document.getElementById('cake');

    if (cake) {
        LAYERS.forEach(function (part) {
            var markup = PARTS[part.key];
            if (!markup) {
                console.warn('Falta el SVG "' + part.key + '"');
                return;
            }

            uid += 1;
            var svg = parseSvg(namespace(markup), '0 0 600 850');
            if (!svg) return;

            var layer = document.createElement('div');
            layer.className = 'layer ' + part.cls;
            layer.style.setProperty('--d', part.delay + 's');
            layer.style.setProperty('--oy', part.oy);
            svg.classList.add('layer-svg');

            layer.appendChild(svg);
            cake.appendChild(layer);
        });
    }
    function buildFlower(spec) {
        var markup = PARTS.flor;
        if (!markup) return null;

        uid += 1;
        var svg = parseSvg(namespace(markup));
        if (!svg) return null;
        var paths = svg.querySelectorAll('path');
        paths.forEach(function (path, index) {
            if (index === 0) {
                path.classList.add('stem');
                path.setAttribute('pathLength', '1');
            } else if (index === 1) {
                path.classList.add('leaf', 'leaf--right');
            } else if (index === 2) {
                path.classList.add('leaf', 'leaf--left');
            } else {
                path.classList.add('vein');
            }
        });

        var head = svg.querySelector('[id$="tulip-head"]');
        if (head) {
            head.classList.add('head');
            var petals = head.querySelectorAll('path');
            petals.forEach(function (petal, index) {
                var config = PETALS[index % PETALS.length];
                petal.classList.add('petal');
                petal.style.transformOrigin = config.origin;
                petal.style.setProperty('--pd', config.delay);
            });
        }

        return mountFlower(spec, svg, 'flower');
    }
    function buildLily(spec) {
        var markup = PARTS.lirio;
        if (!markup) return null;

        uid += 1;
        var svg = parseSvg(namespace(markup), '0 0 600 780');
        if (!svg) return null;

        var stem = svg.querySelector('[id$="tallo-y-hojas"]');
        if (stem) stem.classList.add('lily-stem');

        var bud = svg.querySelector('[id$="capullo"]');
        if (bud) bud.classList.add('lily-bud');

        var backPetals = svg.querySelector('[id$="petalos-posteriores"]');
        if (backPetals) backPetals.classList.add('lily-bloom', 'lily-bloom--back');

        var frontPetals = svg.querySelector('[id$="petalos-frontales"]');
        if (frontPetals) frontPetals.classList.add('lily-bloom', 'lily-bloom--front');

        var core = svg.querySelector('[id$="estambres-y-pistilo"]');
        if (core) core.classList.add('lily-bloom--core');

        return mountFlower(spec, svg, 'flower flower--lily');
    }

    var back = document.getElementById('flowersBack');
    var front = document.getElementById('flowersFront');

    FLOWERS.forEach(function (spec) {
        var target = spec.zone === 'back' ? back : front;
        if (!target) return;
        var flower = buildFlower(spec);
        if (flower) target.appendChild(flower);
    });
    LILIES.forEach(function (spec) {
        var target = spec.zone === 'back' ? back : front;
        if (!target) return;
        var lily = buildLily(spec);
        if (lily) target.insertBefore(lily, target.firstChild);
    });
    function random(min, max) {
        return min + Math.random() * (max - min);
    }

    var fx = document.getElementById('fx');
    if (fx) {
        for (var i = 0; i < 12; i += 1) {
            var star = document.createElement('span');
            star.className = 'twinkle';
            star.style.setProperty('--x', random(2, 96).toFixed(1) + '%');
            star.style.setProperty('--y', random(4, 92).toFixed(1) + '%');
            star.style.setProperty('--s', random(4, 10).toFixed(1) + 'px');
            star.style.setProperty('--d', (random(0, 3) + 4.2).toFixed(2) + 's');
            fx.appendChild(star);
        }
    }
    var STAR_PATH = 'M12 1.6 L14.9 8.7 L22.4 9.5 L16.7 14.5 L18.4 21.9 ' +
        'L12 17.9 L5.6 21.9 L7.3 14.5 L1.6 9.5 L9.1 8.7 Z';
    var STARS = [
        { x: '4%', y: '12%', s: '7.5%' },
        { x: '87%', y: '7%', s: '6%' },
        { x: '-3%', y: '40%', s: '6.5%' },
        { x: '90%', y: '37%', s: '8%' },
        { x: '10%', y: '64%', s: '5%' },
        { x: '80%', y: '61%', s: '5.5%' },
        { x: '43%', y: '-1%', s: '6%' },
        { x: '63%', y: '20%', s: '4%' },
        { x: '24%', y: '22%', s: '4%' },
        { x: '2%', y: '86%', s: '4.5%' }
    ];

    if (fx) {
        STARS.forEach(function (spec, index) {
            var star = document.createElement('span');
            star.className = 'star';
            star.style.left = spec.x;
            star.style.top = spec.y;
            star.style.width = spec.s;
            star.style.setProperty('--d', (0.2 + index * 0.12).toFixed(2) + 's');
            star.innerHTML = '<svg class="star-svg" viewBox="0 0 24 24" ' +
                'aria-hidden="true" focusable="false"><path d="' + STAR_PATH + '"/></svg>';
            fx.appendChild(star);
        });
    }

    var ambient = document.getElementById('ambient');
    if (ambient) {
        for (var j = 0; j < 16; j += 1) {
            var petal = document.createElement('span');
            petal.className = 'petal-float';
            petal.style.setProperty('--w', random(6, 13).toFixed(1) + 'px');
            petal.style.left = random(0, 100).toFixed(1) + '%';
            petal.style.setProperty('--dur', random(8, 15).toFixed(1) + 's');
            petal.style.setProperty('--delay', random(0, 12).toFixed(1) + 's');
            petal.style.setProperty('--dx', random(-70, 70).toFixed(0) + 'px');
            petal.style.setProperty('--rot', random(200, 480).toFixed(0) + 'deg');
            ambient.appendChild(petal);
        }
    }
    /* ---------------- Sonido ---------------- */
    var BOING_SRC = 'musica/efecto/boing.mp3';
    var MUSIC_SRC = 'musica/fondo/fondo.mp3';
    var BOING_VOL = 0.3;
    var MUSIC_VOL = 0.34;
    var MUSIC_AT = 5.2; /* segundo en que termina la construcción */

    var sound = {
        music: null,
        timers: [],
        fade: null,
        musicBlocked: false,
        unlockArmed: false
    };

    function stopTimers() {
        sound.timers.forEach(function (id) {
            clearTimeout(id);
        });
        sound.timers = [];
    }

    function after(seconds, fn) {
        sound.timers.push(setTimeout(fn, Math.round(seconds * 1000)));
    }

    function boing() {
        var audio = new Audio(BOING_SRC);
        audio.volume = BOING_VOL;
        var attempt = audio.play();
        if (attempt && attempt.catch) attempt.catch(function () {});
    }

    function fadeMusicTo(target) {
        var music = sound.music;
        if (!music) return;

        if (sound.fade) {
            clearInterval(sound.fade);
            sound.fade = null;
        }

        var step = target > music.volume ? 0.02 : -0.04;
        sound.fade = setInterval(function () {
            var next = music.volume + step;
            music.volume = step > 0 ? Math.min(target, next) : Math.max(target, next);

            if ((step > 0 && music.volume >= target) || (step < 0 && music.volume <= target)) {
                clearInterval(sound.fade);
                sound.fade = null;
            }
        }, 80);
    }

    function armUnlock() {
        if (sound.unlockArmed) return;
        sound.unlockArmed = true;

        var unlock = function () {
            document.removeEventListener('pointerdown', unlock);
            document.removeEventListener('keydown', unlock);
            sound.unlockArmed = false;

            /* Solo si el show ya terminó y la música sigue esperando el primer toque */
            if (!sound.musicBlocked || !body.classList.contains('done')) return;
            if (sound.music && !sound.music.paused) return;
            startMusic();
        };
        document.addEventListener('pointerdown', unlock);
        document.addEventListener('keydown', unlock);
    }

    function startMusic() {
        if (!sound.music) {
            sound.music = new Audio(MUSIC_SRC);
            sound.music.loop = true;
            sound.music.preload = 'auto';
        }

        var music = sound.music;
        if (music.paused) music.currentTime = 0;

        var attempt = music.play();
        sound.musicBlocked = true; /* hasta que el navegador confirme */

        if (!attempt || !attempt.then) {
            sound.musicBlocked = false;
            fadeMusicTo(MUSIC_VOL);
            return;
        }

        attempt.then(function () {
            sound.musicBlocked = false;
            fadeMusicTo(MUSIC_VOL);
        }).catch(function () {
            sound.musicBlocked = true;
            armUnlock();
        });
    }

    function stopMusic() {
        var music = sound.music;
        if (!music) return;

        fadeMusicTo(0);

        var wait = setInterval(function () {
            if (music.volume <= 0.001 || music.paused) {
                clearInterval(wait);
                if (!music.paused) music.pause();
                music.currentTime = 0;
            }
        }, 60);
        sound.timers.push(wait);
    }

    var body = document.body;
    var doneTimer = null;
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

    function play() {
        body.classList.remove('play', 'done');
        void body.offsetWidth; /* reinicia las animaciones */

        clearTimeout(doneTimer);
        stopTimers();
        stopMusic();

        if (reduce.matches) {
            body.classList.add('done');
            startMusic();
            return;
        }

        body.classList.add('play');
        doneTimer = setTimeout(function () {
            body.classList.add('done');
        }, 5200);

        /* Un "boing" por cada objeto que se coloca, con el mismo delay que su animación */
        LAYERS.forEach(function (part) {
            after(part.delay, boing);
        });
        FLOWERS.forEach(function (spec) {
            after(spec.delay, boing);
        });
        LILIES.forEach(function (spec) {
            after(spec.delay, boing);
        });

        after(MUSIC_AT, startMusic);
    }

    var replay = document.getElementById('replay');
    if (replay) {
        replay.addEventListener('click', play);
    }

    play();
})();
