<template>
<div class="row">
   
    <div class="col-xs-12 col-sm-8 col-md-8 col-lg-8" style="margin:auto;">
     <q-breadcrumbs>
        <q-breadcrumbs-el label="Mail" icon="mail" />
        <q-breadcrumbs-el label="" icon="" />
       
    </q-breadcrumbs>
    </div>
    <div class="col-xs-12 col-sm-8 col-md-8 col-lg-8" style="margin:auto;">
        
            <emailComponent />
    </div>
</div>
</template>
<style>
</style>
<script>

import  emailComponent  from "../../components/makubizz/email/emailComponent.vue";


export default {
    name : 'email',
    components : {
        emailComponent,
    }

}
</script>
