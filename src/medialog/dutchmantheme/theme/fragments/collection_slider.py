def get_items(self):
    language = self.context.Language()
    linked = self.data['linked_folder'] or self.data['select_folder'] or self.get_uid()
    if linked:
        folder = self.context.portal_catalog(UID=linked)
        mappe =  folder[0].getObject()
        folder_path = '/'.join(mappe.getPhysicalPath())
        if mappe.portal_type != 'XCollection':
            sorton = 'modified'
            if 'sort_on' in self.data.keys():
                sorton = self.data['sort_on']
            sort_order = 'descending'
            if 'sort_order' in self.data.keys():
                sort_order = str(self.data['sort_order'])            
            return self.context.portal_catalog(path={'query': folder_path, 'depth': 1}, sort_on=sorton, sort_order=sort_order, Language=language)
        
        import pdb; pdb.set_trace()
        query = my_folder.query
        query_dict = {q['i']: q['v'] for q in query if 'i' in q and 'v' in q}
        return self.context.portal_catalog(**query_dict) 


def get_collection(self):
    linked = self.data['linked_folder']  
    if linked:
        folder = self.context.portal_catalog(UID=linked)
        mappe =  folder[0].getObject()       
        return mappe.items()  
    
        query = mappe.query
        query_dict = {q['i']: q['v'] for q in query if 'i' in q and 'v' in q}
        return self.context.portal_catalog(**query_dict) 


def editmode(self):
    form = self.request.form
    if  '_layouteditor' in form:
        return True
    if  'disabled' in self.data:
        return self.data['disabled']  == False
    return False
