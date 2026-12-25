import {existsSync,readFileSync,readdirSync} from 'node:fs'
const deps=Object.keys(JSON.parse(readFileSync('package.json')).dependencies)
for(const name of deps) if(!existsSync('node_modules/'+name+'/package.json')) throw Error(name)
for(const name of ['motion/react','gsap','gsap/ScrollTrigger','three','@react-three/fiber','@splinetool/react-spline','lenis','lucide-react','lottie-react','@rive-app/react-canvas']) console.log(import.meta.resolve(name))
const skills=readdirSync('../.agents/skills')
for(const skill of skills) if(!readFileSync('../.agents/skills/'+skill+'/SKILL.md','utf8').includes('name:')) throw Error(skill)
console.log(deps.length,'packages and',skills.length,'skills verified')
