// import frappeUIPreset from "frappe-ui/src/tailwind/preset"
import frappeUIPreset from "frappe-ui/tailwind"
export default {
	presets: [frappeUIPreset],
	content: [
		"./index.html",
		"./src/**/*.{vue,js,ts,jsx,tsx}",
		"./node_modules/frappe-ui/**/*.{vue,js,ts,jsx,tsx}"

	],
	theme: {
		extend: {},
	},
	plugins: [],
}
