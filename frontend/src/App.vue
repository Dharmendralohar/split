<template>
  <div>
    <router-view />
  </div>
</template>
<script setup>
  import{computed,provide} from "vue"
  import { getFriendListResource } from "@/data/friend"
  const friendList = getFriendListResource()
const friends = computed(() => friendList.list.data || [])


provide('friends',friends)
</script>