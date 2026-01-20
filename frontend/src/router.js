import { userResource } from "@/data/user"
import { createRouter, createWebHistory } from "vue-router"
import { session } from "./data/session"

const routes = [
  {
    path: "/",
    name: "Dashboard",
    component: () => import("@/pages/Dashboard.vue"),
    meta: { requiresAuth: true },
  },
  {
    path:'/new-expense',
    name:'CreateExpense',
    component:()=>import("@/pages/CreateExpense.vue"),
  }
  // {
  //   path: "/account/login",
  //   name: "Login",
  //   component: () => import("@/pages/Login.vue"),
  // },
]

const router = createRouter({
  history: createWebHistory("/frontend"),
  routes,
})

router.beforeEach(async (to, from, next) => {
  // ✅ Login page is always allowed
  if (to.name === "Login") {
    return next()
  }

  let isLoggedIn = session.isLoggedIn

  try {
    await userResource.promise
    isLoggedIn = true
  } catch (error) {
    isLoggedIn = false
  }

  if (!isLoggedIn ) {
    window.location.href = `/login?redirect-to=/frontend`
    return
  }

  next()
})

export default router
